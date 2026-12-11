"""Sıfır bağımlılıklı SVG grafik üretici (uygunluk eğrisi ve Gantt zaman çizelgesi)."""

from pathlib import Path
from typing import List

from ga.chromosome import Chromosome


MACHINE_COLORS = ["#3b82f6", "#10b981", "#f59e0b"]
JOB_PALETTE = [
    "#2563eb", "#059669", "#d97706", "#7c3aed", "#db2777", "#0891b2",
    "#4f46e5", "#16a34a", "#ea580c", "#9333ea", "#e11d48", "#0284c7",
]


def save_fitness_curve_svg(
    best_history: List[int],
    avg_history: List[float],
    lower_bound: float,
    output_path: Path,
) -> None:
    """Nesillere göre en iyi ve ortalama makespan değişimini SVG olarak kaydeder."""
    width, height = 820, 440
    pad_l, pad_r, pad_t, pad_b = 70, 30, 50, 60
    plot_w = width - pad_l - pad_r
    plot_h = height - pad_t - pad_b

    n = len(best_history)
    y_min = min(min(best_history), lower_bound) - 2
    y_max = max(max(avg_history), max(best_history)) + 2
    if y_max == y_min:
        y_max += 1

    def sx(i: int) -> float:
        return pad_l + (i / max(1, n - 1)) * plot_w

    def sy(val: float) -> float:
        return pad_t + plot_h - ((val - y_min) / (y_max - y_min)) * plot_h

    best_pts = " ".join(f"{sx(i):.1f},{sy(v):.1f}" for i, v in enumerate(best_history))
    avg_pts = " ".join(f"{sx(i):.1f},{sy(v):.1f}" for i, v in enumerate(avg_history))
    lb_y = sy(lower_bound)

    grid_lines = []
    for step in range(5):
        val = y_min + (y_max - y_min) * step / 4
        yy = sy(val)
        grid_lines.append(
            f'<line x1="{pad_l}" y1="{yy:.1f}" x2="{width - pad_r}" y2="{yy:.1f}" '
            f'stroke="#e5e7eb" stroke-width="1"/>'
        )
        grid_lines.append(
            f'<text x="{pad_l - 10}" y="{yy + 4:.1f}" text-anchor="end" '
            f'font-size="12" fill="#4b5563">{val:.1f}</text>'
        )

    x_ticks = []
    for step in range(6):
        idx = round((n - 1) * step / 5)
        xx = sx(idx)
        x_ticks.append(
            f'<text x="{xx:.1f}" y="{height - pad_b + 20}" text-anchor="middle" '
            f'font-size="12" fill="#4b5563">{idx}</text>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <rect width="100%" height="100%" fill="#ffffff"/>
  <text x="{width / 2}" y="28" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="17" font-weight="bold" fill="#111827">
    Nesillere Gore Makespan Degisimi (Uygunluk Egrisi)
  </text>
  {''.join(grid_lines)}
  {''.join(x_ticks)}
  <line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{height - pad_b}" stroke="#374151" stroke-width="1.5"/>
  <line x1="{pad_l}" y1="{height - pad_b}" x2="{width - pad_r}" y2="{height - pad_b}" stroke="#374151" stroke-width="1.5"/>

  <line x1="{pad_l}" y1="{lb_y:.1f}" x2="{width - pad_r}" y2="{lb_y:.1f}" stroke="#ef4444" stroke-width="1.5" stroke-dasharray="6,4"/>
  <polyline fill="none" stroke="#9ca3af" stroke-width="2" points="{avg_pts}"/>
  <polyline fill="none" stroke="#2563eb" stroke-width="3" points="{best_pts}"/>

  <text x="{width / 2}" y="{height - 15}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="13" fill="#374151">Nesil (Generation)</text>
  <text x="18" y="{height / 2}" text-anchor="middle" transform="rotate(-90 18,{height / 2})" font-family="Segoe UI, Arial, sans-serif" font-size="13" fill="#374151">Makespan (Dakika)</text>

  <rect x="{width - 250}" y="52" width="215" height="72" rx="6" fill="#f9fafb" stroke="#d1d5db"/>
  <line x1="{width - 235}" y1="72" x2="{width - 205}" y2="72" stroke="#2563eb" stroke-width="3"/>
  <text x="{width - 198}" y="76" font-family="Segoe UI, Arial, sans-serif" font-size="12" fill="#111827">En Iyi Makespan</text>
  <line x1="{width - 235}" y1="92" x2="{width - 205}" y2="92" stroke="#9ca3af" stroke-width="2"/>
  <text x="{width - 198}" y="96" font-family="Segoe UI, Arial, sans-serif" font-size="12" fill="#111827">Ortalama Makespan</text>
  <line x1="{width - 235}" y1="112" x2="{width - 205}" y2="112" stroke="#ef4444" stroke-width="1.5" stroke-dasharray="6,4"/>
  <text x="{width - 198}" y="116" font-family="Segoe UI, Arial, sans-serif" font-size="12" fill="#111827">Teorik Alt Sinir ({lower_bound:.0f})</text>
</svg>"""
    output_path.write_text(svg, encoding="utf-8")


def save_gantt_comparison_svg(
    greedy_chrom: Chromosome,
    ga_chrom: Chromosome,
    job_durations: List[int],
    job_names: List[str],
    num_machines: int,
    output_path: Path,
) -> None:
    """Referans (Acgozlu) ve GA cozumlerinin Gantt zaman cizelgesini SVG olarak kaydeder."""
    width, height = 900, 520
    pad_l, pad_r = 95, 50
    bar_h = 34
    max_time = max(greedy_chrom.makespan or 1, ga_chrom.makespan or 1) + 4
    scale_x = (width - pad_l - pad_r) / max_time

    def draw_section(title: str, chrom: Chromosome, y_start: int) -> str:
        parts = [
            f'<text x="{pad_l}" y="{y_start - 14}" font-family="Segoe UI, Arial, sans-serif" '
            f'font-size="15" font-weight="bold" fill="#111827">{title} (Makespan = {chrom.makespan} dk)</text>'
        ]
        # Makinelere gore is bloklari
        machine_jobs: List[List[tuple[str, int, int]]] = [[] for _ in range(num_machines)]
        for idx, m in enumerate(chrom.genes):
            machine_jobs[m].append((job_names[idx], job_durations[idx], idx))

        for m in range(num_machines):
            yy = y_start + m * (bar_h + 14)
            parts.append(
                f'<text x="{pad_l - 12}" y="{yy + 22}" text-anchor="end" '
                f'font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="bold" fill="#374151">Makine {m + 1}</text>'
            )
            cursor = 0
            for j_name, dur, j_idx in machine_jobs[m]:
                bx = pad_l + cursor * scale_x
                bw = dur * scale_x
                color = JOB_PALETTE[j_idx % len(JOB_PALETTE)]
                parts.append(
                    f'<rect x="{bx:.1f}" y="{yy}" width="{max(bw - 1, 1):.1f}" height="{bar_h}" '
                    f'rx="4" fill="{color}" stroke="#ffffff" stroke-width="1"/>'
                )
                if bw >= 26:
                    parts.append(
                        f'<text x="{bx + bw / 2:.1f}" y="{yy + 21}" text-anchor="middle" '
                        f'font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#ffffff" font-weight="bold">'
                        f'{j_name}({dur})</text>'
                    )
                cursor += dur
            parts.append(
                f'<text x="{pad_l + cursor * scale_x + 8:.1f}" y="{yy + 21}" '
                f'font-family="Segoe UI, Arial, sans-serif" font-size="12" fill="#111827" font-weight="bold">'
                f'{cursor} dk</text>'
            )

        mk_x = pad_l + (chrom.makespan or 0) * scale_x
        parts.append(
            f'<line x1="{mk_x:.1f}" y1="{y_start - 4}" x2="{mk_x:.1f}" y2="{y_start + num_machines * (bar_h + 14) - 8}" '
            f'stroke="#ef4444" stroke-width="2" stroke-dasharray="5,3"/>'
        )
        return "\n  ".join(parts)

    greedy_svg = draw_section("1) Referans Yontem: En Az Yuklu Makineye Atama", greedy_chrom, 80)
    ga_svg = draw_section("2) Genetik Algoritma (En Iyi Cozum)", ga_chrom, 305)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <rect width="100%" height="100%" fill="#ffffff"/>
  <text x="{width / 2}" y="30" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">
    Makine Yuk Dagilimi ve Gantt Zaman Cizelgesi Karsilastirmasi
  </text>
  {greedy_svg}
  {ga_svg}
</svg>"""
    output_path.write_text(svg, encoding="utf-8")


def save_ga_steps_svg(output_path: Path) -> None:
    """Slayt 4 icin Secilim, Caprazlama ve Mutasyon adimlarini renkli kutularla gosteren SVG uretir."""
    p1 = [3, 1, 2, 2, 1, 3, 1, 3, 2, 3, 3, 1, 1, 3, 3, 3, 1, 2]
    p2 = [1, 1, 3, 1, 1, 3, 2, 3, 2, 2, 3, 2, 2, 3, 1, 1, 3, 2]
    cut = 10
    c1 = p1[:cut] + p2[cut:]
    c2 = p2[:cut] + p1[cut:]
    c1_mut = list(c1)
    c1_mut[6] = 3  # J7: 1 -> 3

    width, height = 920, 470
    start_x = 185
    box_w, box_h, gap = 30, 30, 4

    def draw_row(label: str, sub: str, genes: List[int], y: int, colors: List[str], highlight_idx: int = -1) -> str:
        parts = [
            f'<text x="20" y="{y + 14}" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="bold" fill="#111827">{label}</text>',
            f'<text x="20" y="{y + 30}" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#6b7280">{sub}</text>',
        ]
        for i, g in enumerate(genes):
            x = start_x + i * (box_w + gap)
            fill = "#dc2626" if i == highlight_idx else colors[i]
            stroke = "#991b1b" if i == highlight_idx else "#ffffff"
            sw = 2 if i == highlight_idx else 1
            parts.append(
                f'<rect x="{x}" y="{y}" width="{box_w}" height="{box_h}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
            )
            parts.append(
                f'<text x="{x + box_w / 2}" y="{y + 20}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="bold" fill="#ffffff">{g}</text>'
            )
        return "\n  ".join(parts)

    blue = ["#2563eb"] * 18
    green = ["#059669"] * 18
    c1_colors = ["#2563eb"] * cut + ["#059669"] * (18 - cut)
    c2_colors = ["#059669"] * cut + ["#2563eb"] * (18 - cut)

    cut_x = start_x + cut * (box_w + gap) - gap / 2

    # Ustte is numaralari (J1..J18)
    job_headers = "\n  ".join(
        f'<text x="{start_x + i * (box_w + gap) + box_w / 2}" y="68" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="10" fill="#6b7280">J{i + 1}</text>'
        for i in range(18)
    )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <rect width="100%" height="100%" fill="#ffffff"/>
  <text x="{width / 2}" y="32" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">
    Ornek Kromozom Uzerinde Caprazlama ve Mutasyon Adimlari
  </text>
  {job_headers}

  {draw_row("Ebeveyn 1 (Birey 3)", "Makespan = 81 dk", p1, 80, blue)}
  {draw_row("Ebeveyn 2 (Birey 5)", "Makespan = 66 dk", p2, 130, green)}

  <line x1="{cut_x:.1f}" y1="74" x2="{cut_x:.1f}" y2="315" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="6,4"/>
  <text x="{cut_x:.1f}" y="185" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12" font-weight="bold" fill="#d97706">
    Kesim Noktasi = 10
  </text>

  {draw_row("Cocuk 1", "Makespan = 69 dk (Iyilesti!)", c1, 210, c1_colors)}
  {draw_row("Cocuk 2", "Makespan = 73 dk", c2, 260, c2_colors)}

  <line x1="20" y1="328" x2="{width - 20}" y2="328" stroke="#e5e7eb" stroke-width="1.5"/>
  <text x="20" y="355" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="bold" fill="#b91c1c">
    Mutasyon Adimi: Cocuk 1 uzerinde J7 (7. is) M1 -&gt; M3 olarak degisir
  </text>
  {draw_row("Mutasyonlu Cocuk 1", "Makespan = 77 dk", c1_mut, 375, c1_colors, highlight_idx=6)}

  <rect x="20" y="425" width="14" height="14" rx="3" fill="#2563eb"/>
  <text x="40" y="437" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#374151">Ebeveyn 1 genleri</text>
  <rect x="165" y="425" width="14" height="14" rx="3" fill="#059669"/>
  <text x="185" y="437" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#374151">Ebeveyn 2 genleri</text>
  <rect x="310" y="425" width="14" height="14" rx="3" fill="#dc2626"/>
  <text x="330" y="437" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#374151">Mutasyona ugrayan gen (J7)</text>
</svg>"""
    output_path.write_text(svg, encoding="utf-8")

