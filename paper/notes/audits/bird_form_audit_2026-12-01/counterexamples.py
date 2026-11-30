#!/usr/bin/env python3
"""Run a counterexample for each item judged C (coincidence).

Each database is opened read-only and copied into memory (sqlite3 backup); the change is made on
that copy only, never on the file. Both queries of the item run on the original and on the changed
copy, and the results are compared as sets, as EX compares them. Writes counterexamples.jsonl.

    python3 counterexamples.py
"""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parents[3] / "fedicl-sql" / "data" / "raw" / "bird" / "dev_20240627" / "dev_databases"

# row id -> (description, SQL statements that change the in-memory copy)
CHANGES = {
    "1504": ("Insert one transaction dated 2012-01-15 with Amount 2 and Price 10.", [
        "INSERT INTO transactions_1k (Date, Time, CustomerID, CardID, GasStationID, ProductID, Amount, Price) "
        "SELECT '2012-01-15', '10:00:00', CustomerID, CardID, GasStationID, ProductID, 2, 10 FROM transactions_1k LIMIT 1"]),
    "756": ("Swap the labels of alignment ids 1 and 2.", [
        "UPDATE alignment SET alignment = 'Bad' WHERE id = 1",
        "UPDATE alignment SET alignment = 'Good' WHERE id = 2"]),
    "508": ("Insert a textless Aleksi Briclot card with availability 'arena' and no legalities row.", [
        "INSERT INTO cards (artist, isTextless, availability, uuid, name) "
        "VALUES ('Aleksi Briclot', 1, 'arena', 'audit-0001', 'Audit Card')"]),
    "284": ("Add molecule AUD1 with a carbon atom and a bond of a new type '~' between its two oxygen atoms.", [
        "INSERT INTO molecule VALUES ('AUD1', '-')",
        "INSERT INTO atom VALUES ('AUD1_1', 'AUD1', 'c'), ('AUD1_2', 'AUD1', 'o'), ('AUD1_3', 'AUD1', 'o')",
        "INSERT INTO bond VALUES ('AUD1_2_3', 'AUD1', '~')",
        "INSERT INTO connected VALUES ('AUD1_2', 'AUD1_3', 'AUD1_2_3'), ('AUD1_3', 'AUD1_2', 'AUD1_2_3')"]),
    "952": ("Insert a constructor with one results row of rank 1 and no constructorResults row.", [
        "INSERT INTO constructors (constructorId, constructorRef, name, nationality, url) "
        "VALUES (9999, 'audit', 'Audit Racing', 'British', 'http://example.org/audit')",
        "INSERT INTO results (raceId, driverId, constructorId, rank) SELECT raceId, driverId, 9999, 1 FROM results LIMIT 1"]),
    "402": ("Set isTextless = 1 on one story spotlight card.", [
        "UPDATE cards SET isTextless = 1 WHERE id = (SELECT MIN(id) FROM cards WHERE isStorySpotlight = 1)"]),
    "1002": ("Delete Lance Stroll's results row for the 2017 Australian Grand Prix.", [
        "DELETE FROM results WHERE driverId = 840 AND raceId = "
        "(SELECT raceId FROM races WHERE year = 2017 AND name = 'Australian Grand Prix')"]),
    "1451": ("Add a member with two expenses of 10,000 under one new budget (one event) and one income row.", [
        "INSERT INTO member (member_id, first_name, last_name) VALUES ('audit_m', 'Audit', 'Member')",
        "INSERT INTO budget (budget_id, category, spent, remaining, amount, event_status, link_to_event) "
        "SELECT 'audit_b', 'Food', 0, 0, 0, status, event_id FROM event LIMIT 1",
        "INSERT INTO expense (expense_id, expense_description, expense_date, cost, approved, link_to_member, link_to_budget) "
        "VALUES ('audit_e1', 'x', '2019-10-01', 10000, 'true', 'audit_m', 'audit_b'), "
        "('audit_e2', 'y', '2019-10-02', 10000, 'true', 'audit_m', 'audit_b')",
        "INSERT INTO income (income_id, date_received, amount, source, notes, link_to_member) "
        "VALUES ('audit_i', '2019-10-01', 50, 'Dues', '', 'audit_m')"]),
    "156": ("Insert a DISPONENT disp row (lowest disp_id) for account 7542, the account of the largest loan.", [
        "INSERT INTO disp (disp_id, client_id, account_id, type) VALUES (0, 1, 7542, 'DISPONENT')"]),
    "482": ("Delete the German set_translations rows of sets 10E and JUD.", [
        "DELETE FROM set_translations WHERE language = 'German' AND setCode IN ('10E', 'JUD')"]),
    "951": ("Set points to 1 on one of constructor 72's zero-point constructorResults rows.", [
        "UPDATE constructorResults SET points = 1 WHERE constructorResultsId = "
        "(SELECT MIN(constructorResultsId) FROM constructorResults WHERE constructorId = 72 AND points = 0)"]),
    "1323": ("Set type = 'Fundraiser' on the event 'October Speaker'.", [
        "UPDATE event SET type = 'Fundraiser' WHERE event_name = 'October Speaker'"]),
    "1183": ("Set Patient.Diagnosis of patient 424396 to 'RA'.", [
        "UPDATE Patient SET Diagnosis = 'RA' WHERE ID = 424396"]),
    "260": ("Add molecule AUD2 with a C#C triple bond and a separate bromine atom.", [
        "INSERT INTO molecule VALUES ('AUD2', '-')",
        "INSERT INTO atom VALUES ('AUD2_1', 'AUD2', 'c'), ('AUD2_2', 'AUD2', 'c'), ('AUD2_3', 'AUD2', 'br')",
        "INSERT INTO bond VALUES ('AUD2_1_2', 'AUD2', '#')",
        "INSERT INTO connected VALUES ('AUD2_1', 'AUD2_2', 'AUD2_1_2'), ('AUD2_2', 'AUD2_1', 'AUD2_1_2')"]),
    "1456": ("Add one expense of cost 1,000 by a member other than the two listed, under a budget with spent 0.", [
        "INSERT INTO expense (expense_id, expense_description, expense_date, cost, approved, link_to_member, link_to_budget) "
        "SELECT 'audit_e', 'x', '2019-10-01', 1000, 'true', member_id, 'rec33PFqxLtnp80RJ' FROM member "
        "WHERE first_name || ' ' || last_name NOT IN ('Elijah Allen', 'Sacha Harrison') ORDER BY member_id LIMIT 1"]),
    "103": ("Move the 1994-03-03 issue date to a new card of disposition 9032 (client 9340).", [
        "UPDATE card SET issued = '1990-01-01' WHERE issued LIKE '1994-03-03%'",
        "INSERT INTO card (card_id, disp_id, type, issued) VALUES (99999, 9032, 'classic', '1994-03-03')"]),
    "1532": ("Set the country of the gas stations of chain 2 to 'SVK'.", [
        "UPDATE gasstations SET Country = 'SVK' WHERE ChainID = 2"]),
}


def run(con: sqlite3.Connection, sql: str):
    try:
        return sorted(set(con.execute(sql).fetchall()), key=repr)
    except Exception as e:  # noqa: BLE001
        return f"error: {e}"


def main() -> None:
    items = {x["row_id"]: x for x in map(json.loads, open(HERE / "sample.jsonl"))}
    verdicts = {x["row_id"]: x["verdict"] for x in map(json.loads, open(HERE / "judgments.jsonl"))}
    missing = {r for r, v in verdicts.items() if v == "C"} - set(CHANGES)
    if missing:
        raise SystemExit(f"C items without a counterexample: {sorted(missing)}")
    with open(HERE / "counterexamples.jsonl", "w") as f:
        for row_id, (what, statements) in CHANGES.items():
            x = items[row_id]
            path = DB / x["db_id"] / f"{x['db_id']}.sqlite"
            src = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
            mem = sqlite3.connect(":memory:")
            src.backup(mem)
            src.close()
            before = {"gold": run(mem, x["gold"]), "pred": run(mem, x["predicted"])}
            for s in statements:
                mem.execute(s)
            after = {"gold": run(mem, x["gold"]), "pred": run(mem, x["predicted"])}
            mem.close()
            out = {"row_id": row_id, "change": what, "statements": statements,
                   "before": {k: repr(v)[:300] for k, v in before.items()},
                   "after": {k: repr(v)[:300] for k, v in after.items()},
                   "equal_before": before["gold"] == before["pred"], "equal_after": after["gold"] == after["pred"],
                   "gold_changed": before["gold"] != after["gold"]}
            f.write(json.dumps(out) + "\n")
            print(row_id, "equal before", out["equal_before"], "after", out["equal_after"], "|", out["after"])


if __name__ == "__main__":
    main()
