"""Moisture-budget model used in docs/REVIEW-2026-12-06.md.

Reproduces every number quoted in the review from research/humidity_log.csv.
Run: python3 -I analysis/humidity_model.py   (standard library only)

Model (well-mixed chamber, quasi-steady):
    V dC/dt = Gl (C_out - C) - Gd C - ...        C = absolute humidity, g/m3
  Gl  = leak conductance (gaps, diffusion, breathing), m3/h equivalent
  Gd  = desiccant uptake conductance (bed area, air circulation), m3/h equivalent
  With desiccant far from saturation its surface vapour density is ~0, so at steady state
      C / C_out = Gl / (Gl + Gd)      ->  Gd/Gl = C_out/C - 1
  Without desiccant (Test A): C(t) = C_out - (C_out - C0) exp(-k t), k = Gl/V.

Big caveats: ambient temperature/RH were not logged (assumed 60% RH at 15-20 C),
the TP49 sensor is +/-3 RH points at low RH by the project's own note and reads no lower
than 10%, Test A includes door-opening transients and cooling, and Test C has only two points.
Treat every output as an order-of-magnitude planning number, not a measurement.
"""
import csv, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
es = lambda T: 6.112 * math.exp(17.62 * T / (243.12 + T))          # hPa, Magnus
AH = lambda T, RH: 216.7 * es(T) * RH / 100 / (T + 273.15)         # g/m3

print('1. Recompute research/humidity_log.csv')
rows = list(csv.DictReader(open(ROOT / 'research/humidity_log.csv')))
bad = [r for r in rows if abs(AH(float(r['temp_c']), float(r['rh_pct'])) - float(r['absolute_humidity_g_m3'])) > 0.002]
print(f'   {len(rows)} rows, {len(bad)} absolute-humidity mismatches')

print('\n2. Sensor uncertainty on Test C (+/-3 RH points)')
for T, RH in [(18.4, 13), (12.6, 20)]:
    print(f'   {T} C {RH}%: {AH(T, RH):.2f} g/m3 (range {AH(T, RH - 3):.2f}-{AH(T, RH + 3):.2f})')
print(f'   overnight change {AH(12.6, 20) - AH(18.4, 13):+.2f} g/m3 -> inside the sensor band; no detectable accumulation')

print('\n3. Test A effective exchange rate k (no desiccant, 0 -> 240 min)')
a0, a1 = AH(18.5, 24), AH(13.5, 42)
for Tout in (15, 18, 20):
    ao = AH(Tout, 60); k = -math.log((ao - a1) / (ao - a0)) / 4
    print(f'   ambient {Tout} C / 60% ({ao:.2f} g/m3): k = {k:.3f} /h, time constant {1 / k:.0f} h')
print(f'   thermal breathing alone (18.8 -> 13.4 C) exchanges {(18.8 - 13.4) / 291.95:.1%} of the air -> minor')

print('\n4. Daily ingress at ~8 g/m3 inside/outside difference')
for V in (0.025, 0.040):
    for k in (0.05, 0.08):
        print(f'   V {V * 1000:.0f} L, k {k}/h: {V * k * 8 * 24:.2f} g/day; one door opening ~{V * 8:.2f} g')
print(f'   3A sieves hold roughly 20% of their mass: 249 g -> ~{0.2 * 249:.0f} g water -> capacity is not the limit')

print('\n5. Where Test C sits relative to the 5-10% RH target (at 20 C)')
for Tout in (15, 18, 20):
    ao = AH(Tout, 60)
    now = sorted([AH(18.4, 13) / ao, AH(12.6, 20) / ao])
    tgt = [AH(20, 5) / ao, AH(20, 10) / ao]
    g_now = [1 / x - 1 for x in now]; g_tgt = [1 / x - 1 for x in tgt]
    print(f'   ambient {Tout} C/60%: Gd/Gl now {min(g_now):.1f}-{max(g_now):.1f}; needed {min(g_tgt):.1f}-{max(g_tgt):.1f}; '
          f'improvement x{min(g_tgt) / max(g_now):.1f}-x{max(g_tgt) / min(g_now):.1f}')

print('\n6. Diffusion-only equivalent opening (A/L) implied by k')
D = 2.5e-5  # m2/s, water vapour in air at ~20 C
for V in (0.025, 0.040):
    for k in (0.05, 0.08):
        print(f'   V {V * 1000:.0f} L, k {k}/h -> A/L = {k / 3600 * V / D * 1000:.0f} mm  (e.g. that many mm2 through a 1 mm gap)')
print('   one unused lane via a 3 mm ID x 50 mm bowden: A/L ~ 7.1/50 = 0.14 mm -> ~1% of the total; caps are low value')

print('\n7. Panel permeation (rough literature range for acrylic/polycarbonate, 3 mm, 0.5 m2, dRH 50% at 20 C)')
for barrer in (500, 3000):
    P = barrer * 3.35e-16 * 0.018                      # kg m / (m2 s Pa)
    flux = P * 0.5 * 2339 / 0.003 * 86400 * 1000       # g / (m2 day)
    print(f'   {barrer} barrer: {flux:.2f} g/m2/day -> {flux * 0.5:.2f} g/day over 0.5 m2')
print('   -> could be a large share of total ingress; gap sealing cannot remove it. Measure before assuming.')
