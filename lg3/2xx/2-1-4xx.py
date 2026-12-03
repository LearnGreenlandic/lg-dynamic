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
	sfx(C() | Grep(r'uanga\+Pron\+(Lok|Abl|Trm|Aeq|Ins|Via)\+1Sg.*\+Int\+2Sg'), '\t@PRED'),
	['?\t?\t@CLB'],

	['⇒'],

	['aap\taap\t@INTERJ'],
	[',\t,\t@COMMA'],
	['P1\tP1\t@PRED'],
	['.\t.\t@CLB'],
	])
S.patterns.append([
	sfx(C() | Grep(r'illit\+Pron\+(Lok|Abl|Trm|Aeq|Ins|Via)\+2Sg.*\+Int\+2Sg'), '\t@PRED'),
	['?\t?\t@CLB'],

	['⇒'],

	['aap\taap\t@INTERJ'],
	[',\t,\t@COMMA'],
	['P2\tP2\t@PRED'],
	['.\t.\t@CLB'],
	])
S.patterns.append([
	sfx(C() | Grep(r'uanga\+Pron\+(Lok|Abl|Trm|Aeq|Ins|Via)\+1Pl.*\+Int\+2Sg'), '\t@PRED'),
	['?\t?\t@CLB'],

	['⇒'],

	['aap\taap\t@INTERJ'],
	[',\t,\t@COMMA'],
	['P3\tP3\t@PRED'],
	['.\t.\t@CLB'],
	])
S.patterns.append([
	sfx(C() | Grep(r'ilissi\+Pron\+(Lok|Abl|Trm|Aeq|Ins|Via)\+2Pl.*\+Int\+2Sg'), '\t@PRED'),
	['?\t?\t@CLB'],

	['⇒'],

	['aap\taap\t@INTERJ'],
	[',\t,\t@COMMA'],
	['P4\tP4\t@PRED'],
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
			w[0] = sentence[0].split('\t')[0].replace('uanga', 'illit').replace('+1Sg', '+2Sg').replace('+Int+2Sg', '+Ind+1Sg')
			if w[0] not in S.corpus_kv:
				return
			w[1] = S.corpus_kv[w[0]]
		elif w[0] == 'P2':
			w[0] = sentence[0].split('\t')[0].replace('illit', 'uanga').replace('+Int+2Sg', '+Ind+1Sg').replace('+2Sg', '+1Sg')
			if w[0] not in S.corpus_kv:
				return
			w[1] = S.corpus_kv[w[0]]
		elif w[0] == 'P3':
			w[0] = sentence[0].split('\t')[0].replace('uanga', 'ilissi').replace('+1Pl', '+2Pl').replace('+Int+2Sg', '+Ind+1Sg')
			if w[0] not in S.corpus_kv:
				return
			w[1] = S.corpus_kv[w[0]]
		elif w[0] == 'P4':
			w[0] = sentence[0].split('\t')[0].replace('ilissi', 'uanga').replace('+Int+2Sg', '+Ind+1Sg').replace('+2Pl', '+1Pl')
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
