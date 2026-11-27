"""Recheck the packaged witness pair and one fixed certificate with exact rationals."""
from datetime import date, timedelta
from fractions import Fraction

from ans import ABILITIES, BASE, LocalReader, report
from candidate import strict_json


def load_payload(reader, alias):
    record = reader.record(reader.resolve(alias), ABILITIES)
    return reader.raw(record["body"]["content"])


def require(condition, message):
    if not condition:
        raise ValueError(message)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def read_anchors(raw):
    rows = [line.split() for line in raw.decode("utf-8").splitlines() if line and not line.startswith("#")]
    require(len(rows) == 62, "incorrect number of transcribed days")
    anchors = {}
    for i, (timestamp, value, _, n, flag) in enumerate(rows):
        require(date.fromisoformat(timestamp) == date(2025, 9, 1) + timedelta(days=i),
                "daily transcription is out of order")
        if flag == "..." and int(n) > 0:
            cent = Fraction(value) * 100
            require(cent.denominator == 1, "unexpected anchor precision")
            anchors[i] = cent - 42400
        else:
            require(flag == "*.." and n == "0" and Fraction(value) == Fraction("-999.99"),
                    "unexplained QC or missing value")
    return anchors


def sequence_values(sequence, anchors, box, slope):
    require(len(sequence) == 62, "wrong witness length")
    require(all(sequence[i] == value for i, value in anchors.items()), "witness fails an anchor")
    require(all(box[0] <= value <= box[1] for value in sequence), "witness is outside the box")
    jumps = [right - left for left, right in zip(sequence, sequence[1:])]
    require(all(abs(value) <= slope for value in jumps), "witness violates the slope bound")
    weights = [(-31 if i < 30 else 30 if i < 61 else 0) for i in range(62)]
    return dot(sequence, weights) / 93000, sum(map(abs, jumps)) / 100


def check_certificate(data, anchors, box, slope):
    n = 62
    width = 2 * n - 1
    weight = [-31] * 30 + [30] * 31 + [0]
    inequalities = []
    # Row order is fixed by the numeric projection, first -1 then +1 on each edge.
    for i in range(n - 1):
        for sign in (-1, 1):
            inequalities.append({i: -sign, i + 1: sign, n + i: -1})
    inequalities.append({i: val for i, val in enumerate(weight) if val})
    bounds = [(anchors[i], anchors[i]) if i in anchors else box for i in range(n)]
    bounds.extend([(0, slope)] * (n - 1))
    x, dual, low, high = [[Fraction(x) for x in data[key]] for key in ("point", "rows", "lower", "upper")]
    require(len(x) == len(low) == len(high) == width and len(dual) == len(inequalities),
            "certificate dimensions differ")
    gradient = [p + q for p, q in zip(low, high, strict=True)]
    for row, multiplier in zip(inequalities, dual, strict=True):
        require(sum(x[i] * coefficient for i, coefficient in row.items()) <= 0 and multiplier <= 0,
                "inequality feasibility or multiplier sign fails")
        for i, coefficient in row.items():
            gradient[i] += multiplier * coefficient
    require(all(l <= value <= u and p >= 0 and q <= 0
                for (l, u), value, p, q in zip(bounds, x, low, high, strict=True)),
            "bound feasibility or multiplier sign fails")
    require(gradient == [0] * n + [1] * (n - 1), "dual stationarity fails")
    upper_bound = sum(x[n:])
    lower_bound = sum(l * p + u * q for (l, u), p, q in zip(bounds, low, high, strict=True))
    require(upper_bound == lower_bound == Fraction(data["objective_cents"]), "objectives disagree")
    contrast, variation = sequence_values(x[:n], anchors, box, slope)
    require(contrast == 0 and variation * 100 == upper_bound and dual[-1] < 0,
            "the frontier point or supporting multiplier fails")
    return {"frontier_tv_ppm": str(variation), "at_contrast_ppm": str(contrast),
            "support_slope": str(dual[-1] * 930), "certificate": "verified-in-fixed-model"}


def main():
    reader = LocalReader([BASE])
    anchors = read_anchors(load_payload(reader, "daily-data"))
    box = min(anchors.values()), max(anchors.values())
    witness = strict_json(load_payload(reader, "witness-pair"))
    slope = Fraction(witness["slope_cents"])
    results = {}
    for side in ("negative", "positive"):
        values = [Fraction(value) - 42400 for value in witness[side]["values_cents"]]
        contrast, _ = sequence_values(values, anchors, box, slope)
        require(contrast == Fraction(witness[side]["contrast_ppm"]), "witness contrast disagrees")
        results[side] = str(contrast)
    require(Fraction(results["negative"]) < 0 < Fraction(results["positive"]), "contrast signs do not differ")
    cert = strict_json(load_payload(reader, "frontier-certificate"))
    require(cert["slope_cents"] == witness["slope_cents"], "certificate uses another slope")
    report({"checked_anchors": len(anchors), "witness_contrast_ppm": results,
            "frontier": check_certificate(cert, anchors, box, slope), "scientific_adoption": "none"})


if __name__ == "__main__":
    main()
