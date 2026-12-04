#!/usr/bin/env python3
"""Hardhat CPM scheduler.

Reads an activity CSV, runs a critical path (CPM) calculation on a working-day
calendar, and writes:
  <out>.xml       Microsoft Project XML (MSPDI) - open it with File > Open in MS Project
  <out>_cpm.csv   activity table with early dates, total float, and critical flag
  <out>_manpower.csv  weekly manpower by trade (only if a crew column is filled in)

Input CSV columns (header row required; extra columns are ignored):
  id            unique activity number (integer)
  phase         grouping, becomes a summary task (for example "Rough-in")
  name          activity name
  duration      working days; 0 = milestone
  predecessors  optional, separated by ";" e.g.  3;4SS+2;7FF-1  (FS is default, lag in working days)
  trade         optional, trade (Electrical, Drywall, ...)
  sub           optional, company doing the work; shows in MS Project's Resource Names column
                (falls back to trade when blank)
  area          optional, floor / zone / suite
  crew          optional, average workers per day on this activity
  notes         optional

Usage:
  python3 cpm_schedule.py activities.csv --start 2027-01-04 --out schedule \
      [--workweek 5|6|7] [--holidays 2027-01-18,2027-02-15] [--name "Suite 300 TI"]

Uses only the Python standard library.
"""
import argparse
import csv
import datetime as dt
import re
import sys
from collections import defaultdict
from xml.sax.saxutils import escape

LINK_RE = re.compile(r"^\s*(\d+)\s*(FS|SS|FF|SF)?\s*([+-]\s*\d+)?\s*d?\s*$", re.I)
MSP_LINK_TYPE = {"FF": 0, "FS": 1, "SF": 2, "SS": 3}


def die(msg):
    sys.exit(f"ERROR: {msg}")


class Calendar:
    def __init__(self, start, workweek, holidays):
        self.workdays = {5: {0, 1, 2, 3, 4}, 6: {0, 1, 2, 3, 4, 5}, 7: set(range(7))}[workweek]
        self.holidays = set(holidays)
        self.start = start
        while not self.is_work(self.start):
            self.start += dt.timedelta(days=1)
        self._days = [self.start]

    def is_work(self, d):
        return d.weekday() in self.workdays and d not in self.holidays

    def day(self, i):
        """Date of working day index i (0 = project start)."""
        if i < 0:
            die("negative day index; check leads/negative lags at project start")
        while len(self._days) <= i:
            d = self._days[-1] + dt.timedelta(days=1)
            while not self.is_work(d):
                d += dt.timedelta(days=1)
            self._days.append(d)
        return self._days[i]


def parse_links(text, ids, row_id):
    links = []
    for part in filter(None, (p.strip() for p in (text or "").replace(",", ";").split(";"))):
        m = LINK_RE.match(part)
        if not m:
            die(f"activity {row_id}: can't read predecessor '{part}' (use forms like 3, 3FS+2, 4SS, 5FF-1)")
        pid = int(m.group(1))
        if pid not in ids:
            die(f"activity {row_id}: predecessor {pid} does not exist")
        if pid == row_id:
            die(f"activity {row_id} lists itself as a predecessor")
        ltype = (m.group(2) or "FS").upper()
        lag = int(m.group(3).replace(" ", "")) if m.group(3) else 0
        links.append((pid, ltype, lag))
    return links


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]
    if not rows:
        die("no activities found")
    for col in ("id", "name", "duration"):
        if col not in rows[0]:
            die(f"missing required column '{col}'")
    acts, ids = [], set()
    for r in rows:
        if not r["id"]:
            continue
        try:
            aid = int(r["id"])
            dur = int(float(r["duration"] or 0))
        except ValueError:
            die(f"bad id or duration in row: {r}")
        if aid in ids:
            die(f"duplicate id {aid}")
        if dur < 0:
            die(f"activity {aid}: negative duration")
        ids.add(aid)
        crew = r.get("crew", "")
        acts.append({
            "id": aid, "name": r["name"], "dur": dur, "phase": r.get("phase", "") or "Activities",
            "trade": r.get("trade", ""), "sub": r.get("sub", ""), "area": r.get("area", ""),
            "notes": r.get("notes", ""),
            "crew": float(crew) if crew else 0.0, "pred_text": r.get("predecessors", ""),
        })
    for a in acts:
        a["preds"] = parse_links(a["pred_text"], ids, a["id"])
    return acts


def topo_order(acts):
    by_id = {a["id"]: a for a in acts}
    succ = defaultdict(list)
    indeg = {a["id"]: 0 for a in acts}
    for a in acts:
        for pid, _, _ in a["preds"]:
            succ[pid].append(a["id"])
            indeg[a["id"]] += 1
    queue = [i for i in by_id if indeg[i] == 0]
    order = []
    while queue:
        i = queue.pop(0)
        order.append(i)
        for s in succ[i]:
            indeg[s] -= 1
            if indeg[s] == 0:
                queue.append(s)
    if len(order) != len(acts):
        stuck = sorted(i for i, d in indeg.items() if d > 0)
        die(f"logic loop found among activities {stuck}; fix the predecessors")
    return order, succ


def cpm(acts):
    """Day indices: start = index of first working day; finish = start + dur (exclusive)."""
    by_id = {a["id"]: a for a in acts}
    order, succ = topo_order(acts)
    for i in order:
        a = by_id[i]
        es = 0
        for pid, lt, lag in a["preds"]:
            p = by_id[pid]
            es = max(es, {"FS": p["ef"] + lag, "SS": p["es"] + lag,
                          "FF": p["ef"] + lag - a["dur"], "SF": p["es"] + lag - a["dur"]}[lt])
        a["es"], a["ef"] = es, es + a["dur"]
    end = max(a["ef"] for a in acts)
    for a in acts:
        a["lf"] = end
    for i in reversed(order):
        a = by_id[i]
        lf = end
        for sid in succ[i]:
            s = by_id[sid]
            for pid, lt, lag in s["preds"]:
                if pid != i:
                    continue
                lf = min(lf, {"FS": s["ls"] - lag, "SS": s["ls"] - lag + a["dur"],
                              "FF": s["lf"] - lag, "SF": s["lf"] - lag + a["dur"]}[lt])
        a["lf"], a["ls"] = lf, lf - a["dur"]
        a["tf"] = a["ls"] - a["es"]
        a["critical"] = a["tf"] <= 0
    return end, order


def milestone_at_end(a):
    """A milestone with predecessors sits at the end of the previous working day, as MS Project shows it."""
    return a["dur"] == 0 and a["es"] > 0


def dates(a, cal):
    if milestone_at_end(a):
        d = cal.day(a["es"] - 1)
        return d, d
    start = cal.day(a["es"])
    finish = start if a["dur"] == 0 else cal.day(a["ef"] - 1)
    return start, finish


def resource_name(a):
    """MS Project resource names can't contain commas or square brackets."""
    n = a["sub"] or a["trade"]
    return re.sub(r"[,\[\]]", " ", n).strip()


def iso(d, t):
    return f"{d.isoformat()}T{t}"


def write_xml(acts, cal, out, title, workweek):
    phases = []
    for a in acts:
        if a["phase"] not in phases:
            phases.append(a["phase"])
    uid = 0
    lines = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
             '<Project xmlns="http://schemas.microsoft.com/project">',
             f"<Name>{escape(title)}.xml</Name><Title>{escape(title)}</Title>",
             "<ScheduleFromStart>1</ScheduleFromStart>",
             f"<StartDate>{iso(cal.start, '08:00:00')}</StartDate>",
             "<CalendarUID>1</CalendarUID><DefaultStartTime>08:00:00</DefaultStartTime>",
             "<DefaultFinishTime>17:00:00</DefaultFinishTime><MinutesPerDay>480</MinutesPerDay>",
             f"<MinutesPerWeek>{480 * workweek}</MinutesPerWeek><DaysPerMonth>20</DaysPerMonth>",
             "<DurationFormat>7</DurationFormat>",
             "<Calendars><Calendar><UID>1</UID><Name>Hardhat Project Calendar</Name>",
             "<IsBaseCalendar>1</IsBaseCalendar><WeekDays>"]
    # MS Project DayType: 1=Sunday ... 7=Saturday. Python weekday: 0=Monday ... 6=Sunday.
    for daytype in range(1, 8):
        pyday = (daytype - 2) % 7
        if pyday in cal.workdays:
            lines.append(f"<WeekDay><DayType>{daytype}</DayType><DayWorking>1</DayWorking><WorkingTimes>"
                         "<WorkingTime><FromTime>08:00:00</FromTime><ToTime>12:00:00</ToTime></WorkingTime>"
                         "<WorkingTime><FromTime>13:00:00</FromTime><ToTime>17:00:00</ToTime></WorkingTime>"
                         "</WorkingTimes></WeekDay>")
        else:
            lines.append(f"<WeekDay><DayType>{daytype}</DayType><DayWorking>0</DayWorking></WeekDay>")
    for h in sorted(cal.holidays):
        lines.append(f"<WeekDay><DayType>0</DayType><DayWorking>0</DayWorking><TimePeriod>"
                     f"<FromDate>{iso(h, '00:00:00')}</FromDate><ToDate>{iso(h, '23:59:00')}</ToDate>"
                     "</TimePeriod></WeekDay>")
    lines.append("</WeekDays></Calendar></Calendars><Tasks>")
    # Assign UIDs first (summary task per phase, then its activities) so links can reference them.
    act_uid = {}
    for ph in phases:
        uid += 1
        for a in (x for x in acts if x["phase"] == ph):
            uid += 1
            act_uid[a["id"]] = uid
    task_xml = []
    uid = 0
    row = 0
    for ph in phases:
        uid += 1
        row += 1
        task_xml.append(f"<Task><UID>{uid}</UID><ID>{row}</ID><Name>{escape(ph)}</Name>"
                        "<OutlineLevel>1</OutlineLevel><Summary>1</Summary></Task>")
        for a in (x for x in acts if x["phase"] == ph):
            uid += 1
            row += 1
            note = "; ".join(x for x in (f"Hardhat ID {a['id']}",
                                         f"Trade: {a['trade']}" if a["trade"] else "",
                                         f"Sub: {a['sub']}" if a["sub"] else "",
                                         f"Area: {a['area']}" if a["area"] else "",
                                         f"Crew: {a['crew']:g}" if a["crew"] else "", a["notes"]) if x)
            # Element order follows the MSPDI schema sequence; MS Project rejects out-of-order elements.
            # No Start/Finish: MS Project calculates dates from duration, links, and its calendar, so
            # holiday handling can't change durations on import.
            t = [f"<Task><UID>{uid}</UID><ID>{row}</ID><Name>{escape(a['name'])}</Name>",
                 "<OutlineLevel>2</OutlineLevel>",
                 f"<Duration>PT{a['dur'] * 8}H0M0S</Duration><DurationFormat>7</DurationFormat>",
                 f"<Milestone>{1 if a['dur'] == 0 else 0}</Milestone>",
                 "<ConstraintType>0</ConstraintType>",
                 f"<Notes>{escape(note)}</Notes>"]
            for pid, lt, lag in a["preds"]:
                t.append(f"<PredecessorLink><PredecessorUID>{act_uid[pid]}</PredecessorUID>"
                         f"<Type>{MSP_LINK_TYPE[lt]}</Type><CrossProject>0</CrossProject>"
                         f"<LinkLag>{lag * 4800}</LinkLag><LagFormat>7</LagFormat></PredecessorLink>")
            t.append("</Task>")
            task_xml.append("".join(t))
    lines += task_xml
    lines.append("</Tasks>")
    # Each sub (or trade) becomes a cost resource: it shows in Resource Names without changing
    # durations or creating overallocations. MSPDI resource Type 2 = cost.
    names = []
    for a in acts:
        n = resource_name(a)
        if n and n not in names:
            names.append(n)
    if names:
        res_uid = {n: i + 1 for i, n in enumerate(names)}
        lines.append("<Resources>")
        for n, i in res_uid.items():
            lines.append(f"<Resource><UID>{i}</UID><ID>{i}</ID><Name>{escape(n)}</Name><Type>2</Type></Resource>")
        lines.append("</Resources><Assignments>")
        k = 0
        for a in acts:
            n = resource_name(a)
            if n:
                k += 1
                lines.append(f"<Assignment><UID>{k}</UID><TaskUID>{act_uid[a['id']]}</TaskUID>"
                             f"<ResourceUID>{res_uid[n]}</ResourceUID></Assignment>")
        lines.append("</Assignments>")
    lines.append("</Project>")
    with open(f"{out}.xml", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


def write_csv(acts, cal, out):
    with open(f"{out}_cpm.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "phase", "name", "trade", "sub", "area", "duration_days", "predecessors",
                    "early_start", "early_finish", "late_start", "late_finish", "total_float_days", "critical"])
        for a in acts:
            s, f = dates(a, cal)
            if a["dur"] == 0:
                ls = lf = cal.day(a["ls"] - 1) if a["ls"] > 0 else cal.day(0)
            else:
                ls, lf = cal.day(a["ls"]), cal.day(a["lf"] - 1)
            w.writerow([a["id"], a["phase"], a["name"], a["trade"], a["sub"], a["area"], a["dur"], a["pred_text"],
                        s, f, ls, lf, a["tf"], "YES" if a["critical"] else ""])


def write_manpower(acts, cal, out):
    if not any(a["crew"] for a in acts):
        return False
    weekly = defaultdict(lambda: defaultdict(float))
    workdays_in_week = defaultdict(int)
    for i in range(max(a["ef"] for a in acts)):
        d = cal.day(i)
        workdays_in_week[d - dt.timedelta(days=d.weekday())] += 1
    trades = []
    for a in acts:
        if not a["crew"] or not a["dur"]:
            continue
        t = a["trade"] or "Unassigned"
        if t not in trades:
            trades.append(t)
        for i in range(a["es"], a["ef"]):
            d = cal.day(i)
            wk = d - dt.timedelta(days=d.weekday())
            weekly[wk][t] += a["crew"]
    with open(f"{out}_manpower.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["week_of"] + trades + ["total_avg_daily"])
        for wk in sorted(weekly):
            days = workdays_in_week[wk] or 1
            vals = [round(weekly[wk][t] / days, 1) for t in trades]
            w.writerow([wk] + vals + [round(sum(vals), 1)])
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--start", required=True, help="project start date YYYY-MM-DD")
    ap.add_argument("--out", default="schedule")
    ap.add_argument("--workweek", type=int, choices=(5, 6, 7), default=5)
    ap.add_argument("--holidays", default="", help="comma-separated YYYY-MM-DD dates")
    ap.add_argument("--name", default="Project Schedule")
    args = ap.parse_args()
    try:
        start = dt.date.fromisoformat(args.start)
        hol = [dt.date.fromisoformat(h.strip()) for h in args.holidays.split(",") if h.strip()]
    except ValueError as e:
        die(f"bad date: {e}")
    acts = load(args.csv)
    cal = Calendar(start, args.workweek, hol)
    end, _ = cpm(acts)
    write_xml(acts, cal, args.out, args.name, args.workweek)
    write_csv(acts, cal, args.out)
    mp = write_manpower(acts, cal, args.out)
    finish = cal.day(end - 1)
    crit = [a for a in acts if a["critical"]]
    print(f"Start: {cal.start}  Finish: {finish}  Working days: {end}")
    print(f"Activities: {len(acts)}  Critical: {len(crit)}")
    print("Critical path: " + " > ".join(str(a["id"]) for a in sorted(crit, key=lambda x: (x["es"], x["ef"]))))
    neg = [a for a in acts if a["tf"] < 0]
    if neg:
        print(f"WARNING: negative float on {[a['id'] for a in neg]}")
    print(f"Wrote {args.out}.xml, {args.out}_cpm.csv" + (f", {args.out}_manpower.csv" if mp else ""))


if __name__ == "__main__":
    main()
