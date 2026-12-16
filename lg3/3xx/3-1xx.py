#!/usr/bin/env python3
import os
import re
import sys

dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(dir)
sys.path.append(dir + '/../../_lib')
from shared import *
import shared as S

load_corpus('3xx-corpus.txt')

S.patterns.append([
	sfx(C() | Grep(r'(Hprof|MIU|Mask|Fem|Hfam).*Rel\+Sg') | Inv(r'qatanngut.*QATE'), '\t@SUBJ>'),
	sfx(C() | Grep(r'\+QATE\+GE\+Sem/have\+NNGIT.*\+Cau.*3Sg\+(1SgO|2SgO|1PlO|2PlO)') | Inv(r'(tunuliaqut|taaguut|qaammat|pissut|pilersaarut|piffissaq|paffequt|ajor|atassut|qatanngut\+Sem/Hfam\+QAR|TIP)'), '\t@CAU>'),
	sfx(C() | Grep(r'uanga\+Pron\+Abs\+1Sg'), '\t@SUBJ>'),
	['P1\tP1\t@PRED'],
	['.\t.\t@CLB'],
	])
S.patterns.append([
	sfx(C() | Grep(r'(Hprof|MIU|Mask|Fem|Hfam).*Rel\+Pl') | Inv(r'qatanngut.*QATE') | Inv(r'(anaana|ataata|ui|nuliaq|aappaq).*1SgPoss'), '\t@SUBJ>'),
	sfx(C() | Grep(r'\+QATE\+GE\+Sem/have\+NNGIT.*\+Cau.*3Sg\+(1SgO|2SgO|1PlO|2PlO)') | Inv(r'(tunuliaqut|taaguut|qaammat|pissut|pilersaarut|piffissaq|paffequt|ajor|atassut|qatanngut\+Sem/Hfam\+QAR|TIP)'), '\t@CAU>'),
	sfx(C() | Grep(r'uanga\+Pron\+Abs\+1Pl'), '\t@SUBJ>'),
	['P2\tP2\t@PRED'],
	['.\t.\t@CLB'],
	])
S.patterns.append([
	sfx(C() | Grep(r'(Hprof|MIU|Mask|Fem|Hfam).*Rel\+Sg') | Inv(r'qatanngut.*QATE'), '\t@SUBJ>'),
	sfx(C() | Grep(r'\+QATE\+GE\+Sem/have\+NNGIT.*\+Cau.*4Sg\+(1SgO|2SgO|1PlO|2PlO)') | Inv(r'(tunuliaqut|taaguut|qaammat|pissut|pilersaarut|piffissaq|paffequt|ajor|atassut|qatanngut\+Sem/Hfam\+QAR|TIP)'), '\t@CAU>'),
	['P3\tP3\t@PRED'],
	['.\t.\t@CLB'],
	])

cartesian()

Qs = []
def q(sentence):
	Q = []
	for w in sentence:
		w = w.split('\t')
		if w[0] == 'P1':
			w[0] = re.sub(r'^(.*)\+QATE\+GE\+Sem/have\+NNGIT.*\+Cau.*$', r'\1+NIAR+Sem/plan+NNGIT+V+Ind+1Sg', sentence[1].split('\t')[0])
			if w[0] not in S.corpus_kv:
				return
			w[1] = S.corpus_kv[w[0]]
		elif w[0] == 'P2':
			w[0] = re.sub(r'^(.*)\+QATE\+GE\+Sem/have\+NNGIT.*\+Cau.*$', r'\1+NIAR+Sem/plan+NNGIT+V+Ind+1Pl', sentence[1].split('\t')[0])
			if w[0] not in S.corpus_kv:
				return
			w[1] = S.corpus_kv[w[0]]
		elif w[0] == 'P3':
			w[0] = re.sub(r'^(.*)\+QATE\+GE\+Sem/have\+NNGIT.*\+Cau.*$', r'\1+NNGIT+V+Ind+3Sg', sentence[1].split('\t')[0])
			if w[0] not in S.corpus_kv:
				return
			w[1] = S.corpus_kv[w[0]]
		Q.append(w)
	Qs.append([Q, trim_ucfirst(' '.join([w[1] for w in Q]))])

for sentence in S.sentences:
	q(sentence)

for q in Qs:
	print(f'{q[1]}')

write_qs(Qs, txt=True)
