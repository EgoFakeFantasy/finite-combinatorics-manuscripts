#!/usr/bin/env python3
"""Finite independent checks for BRS_3^step(6), G_3 convention.

The huge optimum is NOT expanded. The proof establishes it symbolically.
This script checks the 64 words/33 normal forms and tests the exact clock
formula against the literal exponent dynamics on bounded finite runs.
Only the Python standard library is used.
"""
from collections import Counter
from itertools import product
import json


def minimum(r):
    return 0 if r == 1 else 1 if r == 2 else 2


def compositions(total, dimensions):
    if dimensions == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, dimensions - 1):
            yield (first,) + rest


def normal_forms(length):
    # Public representation: highest exponent first, as in the article.
    forms = []
    for breadth in range(1, length + 3):
        base_low = [minimum(r) for r in range(1, breadth)] + [1]
        remaining = length - sum(base_low)
        if remaining < 0:
            continue
        for excess in compositions(remaining, breadth):
            low = [a + b for a, b in zip(base_low, excess)]
            forms.append(tuple(reversed(low)))
    return sorted(forms, key=lambda e: (len(e), e))


def word_of(exponents):
    breadth = len(exponents)
    return ''.join(str(1 if r % 2 else 2) * e
                   for r, e in zip(range(breadth, 0, -1), exponents))


def is_normal(low):
    return (not low or
            low[-1] >= 1 and
            all(low[r - 1] >= minimum(r) for r in range(1, len(low))))


def direct_step(low, t):
    assert low and t >= 1 and is_normal(low)
    e = list(low)
    breadth = len(e)
    r = next((r for r in range(1, breadth)
              if e[r - 1] > minimum(r)), breadth)
    e[r - 1] -= 1
    if r > 1:
        e[r - 2] += t
    while e and e[-1] == 0:
        e.pop()
    assert is_normal(e)
    return tuple(e)


def direct_finish(exponents, first_clock=1, step_limit=50_000):
    low = tuple(reversed(exponents))
    for elapsed in range(step_limit):
        low = direct_step(low, first_clock + elapsed)
        if not low:
            return first_clock + elapsed + 1
    return None


def repeat(fn, count, value):
    for _ in range(count):
        value = fn(value)
    return value


def h(t):
    return 2 * t + 1


def f(t):
    return (1 << t) * (t + 2) - 1


def g_small(t):
    # Called only for t=1 or 2, whose full results are manageable.
    return repeat(f, t, t + 1)


STEP_LIMIT = 50_000
CEILING = STEP_LIMIT + 2


def h_capped(t):
    return min(CEILING, h(t))


def f_capped(t):
    if t >= CEILING or t > CEILING.bit_length():
        return CEILING
    return min(CEILING, f(t))


def g_capped(t):
    if t >= CEILING:
        return CEILING
    value = t + 1
    for _ in range(t):
        value = f_capped(value)
        if value == CEILING:
            break
    return min(value, CEILING)


def formula_clock(exponents):
    """Final clock, capped at CEILING; formula is derived in proof §§3–5."""
    p = len(exponents)
    if p == 1:
        return exponents[0] + 1
    if p == 2:
        a, d = exponents
        return repeat(h_capped, a, d + 1)
    if p == 3:
        a, second, d = exponents
        t = repeat(h_capped, second - 1, d + 1)
        return h_capped(repeat(f_capped, a, t))
    if p == 4:
        a, third, second, d = exponents
        t = repeat(h_capped, second - 1, d + 1)
        t = repeat(f_capped, third - 2, t)
        t = repeat(g_capped, a, t)
        return h_capped(f_capped(f_capped(t)))
    assert exponents == (1, 2, 2, 1, 0)
    t = repeat(g_capped, 3, 2)
    return h_capped(f_capped(f_capped(t)))


def check_word_classes(forms):
    words = [''.join(w) for w in product('12', repeat=6)]
    parent = {w: w for w in words}

    def find(w):
        while parent[w] != w:
            parent[w] = parent[parent[w]]
            w = parent[w]
        return w

    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[max(a, b)] = min(a, b)

    edge_count = 0
    for w in words:
        for j in range(4):
            middle = w[j:j + 3]
            if middle in ('121', '212'):
                replacement = '212' if middle == '121' else '121'
                union(w, w[:j] + replacement + w[j + 3:])
                edge_count += 1
    components = {}
    for w in words:
        components.setdefault(find(w), []).append(w)
    normal_by_component = Counter(find(word_of(e)) for e in forms)
    assert len(components) == 33
    assert set(normal_by_component) == set(components)
    assert set(normal_by_component.values()) == {1}
    return len(components), edge_count // 2


def check_clearing_phases():
    cases = 0
    for r in range(1, 5):
        # A higher top layer ensures that the tested decrement is internal.
        for clock in range(1, 9) if r <= 3 else (1,):
            before = tuple([minimum(i) for i in range(1, r)] +
                           [minimum(r) + 1, 1])
            target = tuple([minimum(i) for i in range(1, r + 1)] + [1])
            state, t = before, clock
            while state != target:
                assert t - clock < 10_000
                state = direct_step(state, t)
                t += 1
            expected = (clock + 1 if r == 1 else h(clock) if r == 2
                        else f(clock) if r == 3 else g_small(clock))
            assert t == expected, (r, clock, t, expected)
            cases += 1
    return cases


def main():
    forms = normal_forms(6)
    counts = Counter(map(len, forms))
    assert counts == {1: 1, 2: 6, 3: 15, 4: 10, 5: 1}
    assert len(forms) == 33
    components, graph_edges = check_word_classes(forms)
    finite_results = []
    over_limit = []
    for exponents in forms:
        direct = direct_finish(exponents, step_limit=STEP_LIMIT)
        predicted = formula_clock(exponents)
        if predicted < CEILING:
            assert direct == predicted, (exponents, direct, predicted)
            finite_results.append({'exponents': exponents, 'steps': direct - 1})
        else:
            assert direct is None, (exponents, direct, predicted)
            over_limit.append(exponents)

    assert direct_finish((2, 2)) - 1 == 14
    assert direct_finish((1, 1, 1)) - 1 == 30
    # Last top block disappears while its lower minimum survives.
    assert direct_step((0, 1, 2, 2, 1), 1) == (0, 1, 2, 3)
    assert direct_step((0, 1, 1), 1) == (0, 2)
    assert g_small(1) == 15
    assert g_small(2) == 41 * 2**39 - 1 == 22_539_988_369_407
    phase_cases = check_clearing_phases()

    print(json.dumps({
        'status': 'PASS',
        'length_six_words': 64,
        'braid_relation_edges': graph_edges,
        'equivalence_classes': components,
        'normal_forms_by_breadth': dict(sorted(counts.items())),
        'phase_checks': phase_cases,
        'direct_step_limit_per_form': STEP_LIMIT,
        'completed_cases': finite_results,
        'cases_strictly_beyond_limit': over_limit,
        'exact_small_g2': g_small(2),
        'unique_optimal_exponents': [1, 2, 2, 1, 0],
        'symbolic_optimum_steps': '2 * f(f(g(g(g(2)))))',
        'limitation': ('Optimality and the enormous tail are proved '
                       'symbolically in the companion manuscript, '
                       'not verified by expanding the final integer.')
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
