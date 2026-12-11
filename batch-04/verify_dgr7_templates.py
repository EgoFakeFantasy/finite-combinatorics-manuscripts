#!/usr/bin/env python3
"""Independent finite support-template checks for the seven-label DGR proof.

Python standard library only. This checks finite
combinatorial facts used in the hand proof; it does NOT enumerate all weight
functions and does not replace the hand proofs of the reductions or of zero
graph existence. No SAT solver or external files are used by verify().
"""
from collections import Counter
import hashlib
from itertools import combinations, product
import json
import sys
from pathlib import Path


LABELS = tuple(range(7))


def edge(a,b):
    return tuple(sorted((a,b)))


def nonempty_subsets(values):
    values=tuple(values)
    for mask in range(1,1<<len(values)):
        yield tuple(values[i] for i in range(len(values)) if (mask>>i)&1)


def term(source,*vertices):
    return source, tuple(sorted(vertices))


def verify():
    counts=Counter()
    q_families={name:set() for name in ('r1','r2','matching')}
    digest=hashlib.sha256()
    max_terms=0
    total_comparisons=0
    shared_edge_comparisons=0
    examples={}

    def check(family,Q,terms,fixed=None,zero_singles=(),assumed_zero=(),
              all_one_triples=(),all_labels=False,parameters=None):
        nonlocal max_terms,total_comparisons,shared_edge_comparisons
        Q=frozenset(Q)
        fixed=fixed or {}
        assumed_zero={tuple(sorted(v)) for v in assumed_zero}
        all_one_triples={tuple(sorted(v)) for v in all_one_triples}
        old=set()
        last=-1
        sizes=Counter()
        zero_flags=[]
        for i,(source,vertices) in enumerate(terms):
            V=set(vertices)
            assert len(V)==len(vertices) and V and V<=set(LABELS)
            new=V-old
            assert len(new)==1,(family,'new vertex',i,terms)
            v=next(iter(new))
            assert v>last,(family,'label order',i,terms)
            assert max(V)==v
            if source=='first':
                assert i==0 and len(V)==1
                zero=False
            elif source=='minimal_single':
                assert len(V)==1 and len(old)<=2
                assert all(edge(u,v) not in Q for u in old)
                assert all(tuple(sorted((*p,v))) in all_one_triples
                           for p in combinations(sorted(old),2))
                zero=False
            elif source=='zero_single':
                assert len(V)==1 and v in zero_singles
                zero=True
            elif source=='zero_pair':
                assert len(V)==2 and tuple(vertices) in Q
                zero=True
            elif source=='independent_zero_triple':
                assert len(V)==3
                assert not any(p in Q for p in combinations(vertices,2)),(family,vertices,Q)
                zero=True
            elif source=='assumed_zero_triple':
                assert len(V)==3 and tuple(vertices) in assumed_zero
                zero=True
            else:
                raise AssertionError(('unknown source',source))
            for (row,p),value in fixed.items():
                if row==i:
                    assert set(p)<=V and len(p)==2 and value in (0,1)
            sizes[len(V)]+=1
            zero_flags.append(zero)
            old|=new
            last=v
        assert max(sizes.values())>=3,(family,'no three equal sizes')
        if all_labels:
            assert old==set(LABELS) and len(terms)==7
        # Every common edge must either be absent (intersection <=1) or be
        # explicitly constrained to the same bit in both terms. All other
        # actual graph bits remain arbitrary, as the hand proof requires.
        for i,j in combinations(range(len(terms)),2):
            total_comparisons+=1
            common=sorted(set(terms[i][1])&set(terms[j][1]))
            for p in combinations(common,2):
                assert (i,p) in fixed and (j,p) in fixed,(family,'uncontrolled common edge',i,j,p)
                assert fixed[i,p]==fixed[j,p],(family,'inconsistent common edge',i,j,p)
                shared_edge_comparisons+=1
        # No large-graph weight can defeat these displayed templates: all
        # selected terms after step three have known weight zero.
        assert all(zero_flags[3:]),(family,'late nonzero step')
        counts[family]+=1
        max_terms=max(max_terms,len(terms))
        record={'family':family,'Q':sorted(Q),'terms':terms,
                'fixed_common_edge_bits':[[i,list(p),b] for (i,p),b in sorted(fixed.items())],
                'parameters':parameters or {}}
        digest.update((json.dumps(record,sort_keys=True,separators=(',',':'))+'\n').encode())
        examples.setdefault(family,record)

    # Every Q with heads {2,s}; enumerate all nonempty predecessor sets and
    # every zero-pair support used by the displayed template.
    for s in range(3,7):
        for A in nonempty_subsets(range(2)):
            for B in nonempty_subsets(range(s)):
                Q=frozenset([edge(u,2) for u in A]+[edge(u,s) for u in B])
                q_families['r2'].add(tuple(sorted(Q)))
                for u2 in A:
                    used_B=B if s<6 else (None,)
                    for us in used_B:
                        base=[term('first',0),term('minimal_single',1),term('zero_pair',u2,2)]
                        if s==3:
                            terms=base+[term('zero_pair',us,3),term('independent_zero_triple',0,1,4),
                                        term('independent_zero_triple',2,4,5),term('independent_zero_triple',3,5,6)]
                        elif s==4:
                            terms=base+[term('independent_zero_triple',0,1,3),term('zero_pair',us,4),
                                        term('independent_zero_triple',2,3,5),term('independent_zero_triple',4,5,6)]
                        elif s==5:
                            terms=base+[term('independent_zero_triple',0,1,3),term('independent_zero_triple',2,3,4),
                                        term('zero_pair',us,5),term('independent_zero_triple',0,4,6)]
                        else:
                            terms=base+[term('independent_zero_triple',0,1,3),term('independent_zero_triple',2,3,4),
                                        term('independent_zero_triple',0,4,5)]
                        check('r2_s'+str(s),Q,terms,parameters={'u2':u2,'us':us})

    # Both orientations of all r>=3 matching cases, including every possible
    # assignment to the anchor bits used by each pigeonhole branch.
    for r in range(3,6):
        for s in range(r+1,7):
            for a in (0,1):
                Q=frozenset((edge(a,r),edge(1-a,s)))
                q_families['matching'].add(tuple(sorted(Q)))
                base=[term('first',0),term('minimal_single',1)]
                if s==6:
                    C=tuple(c for c in range(2,6) if c!=r)
                    for bits in product((0,1),repeat=3):
                        values=dict(zip(C,bits))
                        c,d=next((c,d) for c,d in combinations(C,2) if values[c]==values[d])
                        terms=base+[term('independent_zero_triple',0,1,c),term('independent_zero_triple',0,1,d),
                                    term('independent_zero_triple',c,d,6)]
                        fixed={(2,(0,1)):values[c],(3,(0,1)):values[d]}
                        check('matching_s6',Q,terms,fixed,parameters={'r':r,'bits':bits})
                elif (r,s)==(3,4):
                    terms=base+[term('independent_zero_triple',0,1,2),term('zero_pair',a,3),term('zero_pair',1-a,4),
                                term('independent_zero_triple',2,3,5),term('independent_zero_triple',4,5,6)]
                    check('matching_3_4',Q,terms,all_labels=True)
                elif (r,s)==(3,5):
                    terms=base+[term('independent_zero_triple',0,1,2),term('zero_pair',a,3),
                                term('independent_zero_triple',2,3,4),term('zero_pair',1-a,5),
                                term('independent_zero_triple',4,5,6)]
                    check('matching_3_5',Q,terms,all_labels=True)
                else:
                    assert (r,s)==(4,5)
                    for e2,e3,e6 in product((0,1),repeat=3):
                        if e2==e3:
                            terms=base+[term('independent_zero_triple',0,1,2),term('independent_zero_triple',0,1,3),
                                        term('independent_zero_triple',2,3,6)]
                            fixed={(2,(0,1)):e2,(3,(0,1)):e3}
                            branch='matching_4_5_equal'
                        else:
                            c=2 if e2==e6 else 3
                            ec=e2 if c==2 else e3
                            assert ec==e6
                            terms=base+[term('independent_zero_triple',0,1,c),term('zero_pair',a,4),
                                        term('independent_zero_triple',c,4,5),term('independent_zero_triple',0,1,6)]
                            fixed={(2,(0,1)):ec,(5,(0,1)):e6}
                            branch='matching_4_5_unequal'
                        check(branch,Q,terms,fixed,parameters={'e2':e2,'e3':e3,'e6':e6})

    # r=1,s=2: enumerate the three possible Q. Two reduce to the already
    # proved clean-six-point lemma; the triangle has two explicit branches.
    for B in nonempty_subsets(range(2)):
        Q=frozenset([(0,1)]+[edge(u,2) for u in B])
        q_families['r1'].add(tuple(sorted(Q)))
        if len(Q)<3:
            assert any(all(v in p for p in Q) for v in LABELS)
            counts['r1_s2_vertex_cover_reduction']+=1
            continue
        terms=[term('first',0),term('zero_pair',0,1),term('zero_pair',1,2),term('assumed_zero_triple',0,2,3),
               term('independent_zero_triple',1,3,4),term('independent_zero_triple',2,4,5)]
        check('r1_s2_zero_023',Q,terms,assumed_zero=((0,2,3),))
        terms=[term('first',0),term('zero_pair',0,2),term('minimal_single',3),term('independent_zero_triple',0,3,4),
               term('independent_zero_triple',2,4,5),term('independent_zero_triple',3,5,6)]
        check('r1_s2_one_023',Q,terms,all_one_triples=((0,2,3),))

    # r=1,s>=3. The zero-singleton-2 templates explicitly introduce all seven
    # labels, including s, so every possible predecessor of B_s is present.
    bitsets=((0,),(1,),(0,1))
    for s in range(3,7):
        c,d,e=tuple(v for v in range(3,7) if v!=s)
        for B in nonempty_subsets(range(s)):
            Q=frozenset([(0,1)]+[edge(u,s) for u in B])
            q_families['r1'].add(tuple(sorted(Q)))
            for us in B:
                terms=[term('first',0),term('zero_pair',0,1),term('zero_single',2)]
                by_new={c:term('independent_zero_triple',0,2,c),
                        d:term('independent_zero_triple',1,2,d),
                        e:term('independent_zero_triple',c,d,e),
                        s:term('zero_pair',us,s)}
                terms += [by_new[v] for v in range(3,7)]
                check('r1_zero_single2_s'+str(s),Q,terms,zero_singles=(2,),all_labels=True,
                      parameters={'us':us,'c':c,'d':d,'e':e})
            # If a compatible zero T012 exists, exhaust both relevant bits of
            # T and every nonempty set of available 02-bits on each early
            # independent triple. This checks both branches are exhaustive.
            for epsilon,alpha in product((0,1),repeat=2):
                for Cbits,Dbits in product(bitsets,repeat=2):
                    if alpha in Cbits or alpha in Dbits:
                        x,y=(c,d) if alpha in Cbits else (d,e)
                        terms=[term('first',0),term('zero_pair',0,1),term('assumed_zero_triple',0,1,2),
                               term('independent_zero_triple',0,2,x),term('independent_zero_triple',1,x,y)]
                        fixed={(1,(0,1)):epsilon,(2,(0,1)):epsilon,
                               (2,(0,2)):alpha,(3,(0,2)):alpha}
                        check('r1_single2_one_matching_bit',Q,terms,fixed,assumed_zero=((0,1,2),),
                              parameters={'epsilon':epsilon,'alpha':alpha,'Cbits':Cbits,'Dbits':Dbits})
                    else:
                        assert Cbits==Dbits==(1-alpha,)
                        terms=[term('first',0),term('minimal_single',2),term('independent_zero_triple',0,2,c),
                               term('independent_zero_triple',0,2,d),term('independent_zero_triple',c,d,e)]
                        fixed={(2,(0,2)):1-alpha,(3,(0,2)):1-alpha}
                        check('r1_single2_one_opposite_bit',Q,terms,fixed,
                              parameters={'epsilon':epsilon,'alpha':alpha,'Cbits':Cbits,'Dbits':Dbits})

            # The alternative with no compatible zero T012 is a schema with
            # arbitrary minimal filler terms. Check the complete third-step
            # competitor catalogue (nine graphs for each fixed 01 bit), then
            # the eventual zero pair's intersection with EVERY possible old
            # support. Minimal filler existence is a hand-proved finite fact.
            assert (0,2) not in Q and (1,2) not in Q
            for epsilon in (0,1):
                competitor_catalogue=[]
                for old_mask in range(4):
                    V={2}|{u for u in (0,1) if (old_mask>>u)&1}
                    pairs=list(combinations(sorted(V),2))
                    for bits in product((0,1),repeat=len(pairs)):
                        E=dict(zip(pairs,bits))
                        if (0,1) in E and E[0,1]!=epsilon:
                            continue
                        if len(V)==1:
                            source='assumed_single2_one'
                        elif len(V)==2:
                            assert tuple(sorted(V)) not in Q
                            source='pair_outside_Q'
                        else:
                            assert V=={0,1,2} and E[0,1]==epsilon
                            source='assumed_no_compatible_zero_T012'
                        competitor_catalogue.append((sorted(V),source))
                assert len(competitor_catalogue)==9
                for us in B:
                    assert us<s
                    for old_mask in range(1<<s):
                        old_support={v for v in range(s) if (old_mask>>v)&1}
                        assert len(old_support & {us,s})<=1
                    counts['r1_single2_one_no_T_extension_schema']+=1

    assert len(q_families['r2'])==348
    assert len(q_families['matching'])==12
    assert len(q_families['r1'])==119
    explicit_templates=sum(v for k,v in counts.items() if k not in (
        'r1_s2_vertex_cover_reduction','r1_single2_one_no_T_extension_schema'))
    assert explicit_templates==5310
    return {
        'status':'PASS',
        'scope':'Finite template support, edge-coherence, branch and competitor checks; not an enumeration of weight functions.',
        'n_labels':7,
        'inclusive_endpoint_under_the_hand_proof':6,
        'support_Q_counts':{k:len(v) for k,v in q_families.items()},
        'explicit_template_instances':explicit_templates,
        'family_counts':dict(sorted(counts.items())),
        'history_pair_comparisons':total_comparisons,
        'shared_edge_equality_comparisons':shared_edge_comparisons,
        'maximum_template_terms':max_terms,
        'canonical_explicit_instance_stream_sha256':digest.hexdigest(),
        'checks':{
            'one_new_label_per_term_and_strict_order':True,
            'zero_pair_support_in_Q':True,
            'claimed_independent_triples_independent_of_Q':True,
            'all_common_edges_checked_against_explicit_bit_equalities':True,
            'all_r1_zero_single2_templates_introduce_all_labels':True,
            'r1_no_T012_third_step_all_nine_competitors_checked':True,
            'no_unintroduced_environment_label_used':True,
            'displayed_terms_after_step_three_have_weight_zero':True,
            'all_matching_anchor_bit_cases_enumerated':True,
            'all_r1_nonempty_available_anchor_bit_sets_enumerated':True,
            'SAT_dependency':False,
        },
        'hand_proof_dependencies':[
            'Reduction to exactly two zero-pair head labels.',
            'Every Q-independent triple has a zero graph unless three singleton terms already succeed.',
            'For heads r>=3 a bad weight forces the stated matching Q.',
            'The r=1 no-compatible-zero-T012 branch forces a successful pair extension.',
            'An arbitrary minimal filler exists because the finite candidate set contains a singleton.',
            'The six-clean-label lemma handles the two vertex-cover reductions.',
        ],
        'one_example_per_family':examples,
    }


if __name__=='__main__':
    if sys.flags.optimize:
        raise RuntimeError('Certificate assertions must remain enabled; do not use Python -O.')
    report=verify()
    target=Path(__file__).resolve().with_name('DGR7_template_verification.json')
    target.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    shown={k:v for k,v in report.items() if k!='one_example_per_family'}
    print(json.dumps(shown,ensure_ascii=False,indent=2))
