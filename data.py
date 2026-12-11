"""
Problem verileri ve temel sabitler.

Problem: 18 bağımsız işin aynı hızda çalışan 3 makineye atanması.
Amaç: En yüksek makine yükünü (makespan) en aza indirmek.
"""

NUM_MACHINES = 3

# 18 bağımsız işin işlem süreleri (dakika cinsinden).
# Toplam işlem süresi = 180 dakika -> Teorik minimum makespan = 180 / 3 = 60 dakika.
JOB_DURATIONS = [
    5, 6, 7, 7, 8, 8,
    8, 9, 9, 10, 10, 11,
    12, 12, 13, 14, 15, 16,
]

JOB_NAMES = [f"J{i + 1}" for i in range(len(JOB_DURATIONS))]


def theoretical_lower_bound() -> float:
    """Tüm işler mükemmel bölünebilseydi ulaşılacak teorik alt sınır."""
    return sum(JOB_DURATIONS) / NUM_MACHINES
