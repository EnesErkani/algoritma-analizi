import argparse
import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

BASE = Path(__file__).resolve().parent
STRUCTURES = ['Binary Search', 'BST', 'AVL', 'Hash Table']
INPUT_TYPES = ['Random', 'Sorted']
INPUT_LABEL = {'Random': 'Rastgele', 'Sorted': 'Artan sıralı'}
SIZES = [1000, 5000, 10000, 50000, 100000, 500000, 1000000]


def read_results(path):
    groups = defaultdict(list)
    with path.open(encoding='utf-8-sig', newline='') as file:
        for row in csv.DictReader(file):
            key = (row['structure'], row['input_type'], int(row['n']))
            groups[key].append(row)

    expected = {(name, kind, n) for name in STRUCTURES
                for kind in INPUT_TYPES for n in SIZES
                if not (name == 'BST' and kind == 'Sorted' and n > 20000)}
    expected.add(('BST', 'Sorted', 20000))
    if set(groups) != expected:
        raise ValueError('Deney kombinasyonları eksik veya hatalı.')

    for key, rows in groups.items():
        if sorted(int(r['repeat']) for r in rows) != [1, 2, 3, 4, 5]:
            raise ValueError(f'Tekrar sayısı hatalı: {key}')
        for r in rows:
            if int(r['successful_queries']) != 50000 or int(r['unsuccessful_queries']) != 50000:
                raise ValueError(f'Sorgu sayısı hatalı: {key}')
            for field, required in [('search_seconds', True),
                                    ('insert_seconds', key[0] != 'Binary Search'),
                                    ('height', key[0] in ('BST', 'AVL'))]:
                raw = r[field].strip()
                if not required:
                    if raw:
                        raise ValueError(f'Beklenmeyen değer: {key}, {field}')
                    continue
                value = float(raw)
                if not math.isfinite(value) or value <= 0:
                    raise ValueError(f'Ölçüm hatası: {key}, {field}')
    return groups


def summarize(groups):
    summary = []
    for (name, kind, n), rows in sorted(groups.items()):
        result = {'structure': name, 'input_type': kind, 'n': n,
                  'repeats': len(rows)}
        for source, prefix in [('insert_seconds', 'insert'),
                               ('search_seconds', 'search'), ('height', 'height')]:
            values = [float(r[source]) for r in rows if r[source].strip()]
            result[prefix + '_mean'] = statistics.mean(values) if values else None
            result[prefix + '_std'] = statistics.stdev(values) if len(values) > 1 else None
            result[prefix + '_median'] = statistics.median(values) if values else None
        summary.append(result)
    return summary


def write_csv(path, rows):
    with path.open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def complexity_ratios(summary):
    rows = []
    for r in summary:
        name, kind, n = r['structure'], r['input_type'], r['n']
        t = r['insert_mean']
        if t is not None:
            if name == 'BST' and kind == 'Sorted':
                model, divisor = 'n^2', n ** 2
            elif name == 'Hash Table':
                model, divisor = 'n', n
            else:
                model, divisor = 'n log2(n)', n * math.log2(n)
            rows.append({'structure': name, 'input_type': kind, 'n': n,
                         'operation': 'insert', 'mean_seconds': t,
                         'expected_function': model, 'T_over_f_n': t / divisor})
        # Sorgu sayısı sabit olduğundan toplam arama maliyeti Q*f(n).
        if name == 'Hash Table':
            model, divisor = '1', 1
        elif name == 'BST' and kind == 'Sorted':
            model, divisor = 'n', n
        else:
            model, divisor = 'log2(n)', math.log2(n)
        t = r['search_mean']
        rows.append({'structure': name, 'input_type': kind, 'n': n,
                     'operation': 'search_100000_queries', 'mean_seconds': t,
                     'expected_function': model, 'T_over_f_n': t / divisor})
    return rows


def draw_plot(summary, kind, metric, folder):
    labels = {'insert': 'Toplam ekleme süresi (s)',
              'search': '100.000 sorgunun toplam arama süresi (s)',
              'height': 'Ağaç yüksekliği (seviye)'}
    titles = {'insert': 'Ekleme süresi', 'search': 'Arama süresi',
              'height': 'Ağaç yüksekliği'}
    markers = ['o', 's', '^', 'D']
    fig, ax = plt.subplots(figsize=(10, 6))
    ticks = set()
    for name, marker in zip(STRUCTURES, markers):
        rows = sorted((r for r in summary if r['structure'] == name
                       and r['input_type'] == kind
                       and r[metric + '_mean'] is not None), key=lambda r: r['n'])
        if not rows:
            continue
        x = [r['n'] for r in rows]
        y = [r[metric + '_mean'] for r in rows]
        ticks.update(x)
        ax.plot(x, y, marker=marker, linewidth=1.8, label=name)
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xticks(sorted(ticks))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:,.0f}'.replace(',', '.')))
    ax.set_xlabel('Eleman sayısı (n) — log ölçek')
    ax.set_ylabel(labels[metric] + ' — log ölçek')
    ax.set_title(f'{INPUT_LABEL[kind]} girdi — {titles[metric]}')
    ax.grid(True, which='major', alpha=.3)
    ax.legend()
    fig.autofmt_xdate(rotation=30, ha='right')
    fig.text(.5, .01, 'Her nokta 5 tekrarın aritmetik ortalamasıdır.', ha='center', fontsize=9)
    fig.tight_layout(rect=(0, .035, 1, 1))
    output = folder / f'{kind.lower()}_{metric}.png'
    fig.savefig(output, dpi=200, bbox_inches='tight')
    plt.close(fig)
    print('Grafik:', output.name)


def main():
    parser = argparse.ArgumentParser(description='Performans sonuçlarını özetler ve grafik çizer.')
    parser.add_argument('--input', type=Path, default=BASE / 'results' / 'benchmark_results.csv')
    parser.add_argument('--output', type=Path, default=BASE / 'results')
    args = parser.parse_args()
    groups = read_results(args.input)
    summary = summarize(groups)
    output = args.output
    graphs = output / 'graphs'
    graphs.mkdir(parents=True, exist_ok=True)
    write_csv(output / 'benchmark_summary.csv', summary)
    write_csv(output / 'complexity_ratios.csv', complexity_ratios(summary))
    for kind in INPUT_TYPES:
        for metric in ['insert', 'search', 'height']:
            draw_plot(summary, kind, metric, graphs)
    print(f'Doğrulandı: {sum(map(len, groups.values()))} deney, {len(groups)} kombinasyon.')
    print('Tablolar:', output / 'benchmark_summary.csv', 've', output / 'complexity_ratios.csv')
    print('GRAFIKLER VE TABLOLAR TAMAMLANDI.')


if __name__ == '__main__':
    main()
