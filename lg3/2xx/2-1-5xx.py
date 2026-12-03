#!/usr/bin/env python3
import os
import sys

dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(dir)
sys.path.append(dir + '/../../_lib')
from shared import *
import shared as S

load_corpus('2xx-corpus.txt')

S.patterns.append([
	sfx(C() | Grep(r'^(isumaqar|oqar)\+Sem/(think|say)(\+NNGIT)?\+V\+Int\+2Sg'), '\t@PRED'),
	sfx(C() | Grep(r'^illit\+Pron\+Trm\+2Sg\s'), '\t@ADVL>'),
	sfx(C() | Grep(r'(^suli|^pulaar|^ilinniar|^aallar|^angerlar|tii\+Sem/drink\+TUR|^piffissaqar).*SSA.*Par\+1Sg') | Inv(r'GE|TIP'), '\t@CL<-CIT'),
	['?\t?\t@CLB'],

	['⇒'],

	['aap\taap\t@INTERJ'],
	[',\t,\t@COMMA'],
	['P1\tP1\t@PRED'],
	sfx(C() | Grep(r'^uanga\+Pron\+Trm\+1Sg\s'), '\t@ADVL>'),
	['P2\tP2\t@CL<-CIT'],
	['.\t.\t@CLB'],
	])
S.patterns.append([
	sfx(C() | Grep(r'^(isumaqar|oqar)\+Sem/(think|say)(\+NNGIT)?\+V\+Int\+2Sg'), '\t@PRED'),
	sfx(C() | Grep(r'^uanga\+Pron\+Trm\+1Sg\s'), '\t@ADVL>'),
	sfx(C() | Grep(r'(^suli|^pulaar|^ilinniar|^aallar|^angerlar|tii\+Sem/drink\+TUR|^piffissaqar).*SSA.*Cont\+2Sg') | Inv(r'GE|TIP'), '\t@CL<-CIT'),
	['?\t?\t@CLB'],

	['⇒'],

	['aap\taap\t@INTERJ'],
	[',\t,\t@COMMA'],
	['P1\tP1\t@PRED'],
	sfx(C() | Grep(r'^illit\+Pron\+Trm\+2Sg\s'), '\t@ADVL>'),
	['P2\tP2\t@CL<-CIT'],
	['.\t.\t@CLB'],
	])
S.patterns.append([
	sfx(C() | Grep(r'^(isumaqar|oqar)\+Sem/(think|say)(\+NNGIT)?\+V\+Int\+2Sg'), '\t@PRED'),
	sfx(C() | Grep(r'^uanga\+Pron\+Trm\+1Pl\s'), '\t@ADVL>'),
	sfx(C() | Grep(r'(^suli|^pulaar|^ilinniar|^aallar|^angerlar|tii\+Sem/drink\+TUR|^piffissaqar).*SSA.*Par\+1Sg') | Inv(r'GE|TIP'), '\t@CL<-CIT'),
	['?\t?\t@CLB'],

	['⇒'],

	['aap\taap\t@INTERJ'],
	[',\t,\t@COMMA'],
	['P1\tP1\t@PRED'],
	sfx(C() | Grep(r'^ilissi\+Pron\+Trm\+2Pl\s'), '\t@ADVL>'),
	['P2\tP2\t@CL<-CIT'],
	['.\t.\t@CLB'],
	])
S.patterns.append([
	sfx(C() | Grep(r'^(isumaqar|oqar)\+Sem/(think|say)(\+NNGIT)?\+V\+Int\+2Sg'), '\t@PRED'),
	sfx(C() | Grep(r'^ilissi\+Pron\+Trm\+2Pl\s'), '\t@ADVL>'),
	sfx(C() | Grep(r'(^suli|^pulaar|^ilinniar|^aallar|^angerlar|tii\+Sem/drink\+TUR|^piffissaqar).*SSA.*Cont\+2Sg') | Inv(r'GE|TIP'), '\t@CL<-CIT'),
	['?\t?\t@CLB'],

	['⇒'],

	['aap\taap\t@INTERJ'],
	[',\t,\t@COMMA'],
	['P1\tP1\t@PRED'],
	sfx(C() | Grep(r'^uanga\+Pron\+Trm\+1Pl\s'), '\t@ADVL>'),
	['P2\tP2\t@CL<-CIT'],
	['.\t.\t@CLB'],
	])

cartesian()

QAs = []
def qa(sentence):
	Q = []
	A = []
	in_a = False
	for w in sentence:
		if w == '⇒':
			in_a = True
			continue

		w = w.split('\t')
		if w[0] == 'P1':
			w[0] = sentence[0].split('\t')[0].replace('+Int+2Sg', '+Ind+1Sg')
			if w[0] not in S.corpus_kv:
				return
			w[1] = S.corpus_kv[w[0]]
		elif w[0] == 'P2':
			w[0] = sentence[2].split('\t')[0].replace('+Par+1Sg', '+Par+2Sg').replace('+Cont+2Sg', '+Cont+1Sg')
			if w[0] not in S.corpus_kv:
				return
			w[1] = S.corpus_kv[w[0]]

		if not in_a:
			Q.append(w)
		else:
			A.append(w)
	QAs.append([Q, A, trim_ucfirst(' '.join([w[1] for w in Q])), trim_ucfirst(' '.join([w[1] for w in A]))])

for sentence in S.sentences:
	qa(sentence)

for qa in QAs:
	print(f'{qa[2]} ⇒ {qa[3]}')

write_qas(QAs, txt=True)
