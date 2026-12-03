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
	C() | Grep(r'(Cau|Con)\+(2Sg|4Sg|2Pl|4Pl)\+1SgO') | Inv(r'(\+TIP\+|QAR\+Sem/have\+QATE\+GE\+)') | Inv(r'(^pi\+|isumaqatigiissut.*|oqummiar)') | Inv(r'Sem/(A\+|ac\+|Lh\+|L\+|anmov|food|con|sem-c|dur|part-clo|sem-l|am|Lciv)'),
	])
S.patterns.append([
	C() | Grep(r'(Cau|Con)\+(1Sg|4Sg|1Pl|4Pl)\+2SgO') | Inv(r'(\+TIP\+|QAR\+Sem/have\+QATE\+GE\+)') | Inv(r'(^pi\+|isumaqatigiissut.*|oqummiar)') | Inv(r'Sem/(A\+|ac\+|Lh\+|L\+|anmov|food|con|sem-c|dur|part-clo|sem-l|am|Lciv)'),
	])
S.patterns.append([
	C() | Grep(r'(Cau|Con)\+(1Sg|2Sg|4Sg|1Pl|2Pl|4Pl)\+3SgO') | Inv(r'(\+TIP\+|QAR\+Sem/have\+QATE\+GE\+)') | Inv(r'^pi\+') | Inv(r'Sem/(A\+|ac\+|Lh\+|L\+|anmov|food|con|sem-c|dur|part-clo|sem-l|am|Lciv)'),
	])
S.patterns.append([
	C() | Grep(r'(Cau|Con)\+(2Sg|4Sg|2Pl|4Pl)\+1PlO') | Inv(r'(\+TIP\+|QAR\+Sem/have\+QATE\+GE\+)') | Inv(r'(^pi\+|isumaqatigiissut.*|oqummiar)') | Inv(r'Sem/(A\+|ac\+|Lh\+|L\+|anmov|food|con|sem-c|dur|part-clo|sem-l|am|Lciv)'),
	])
S.patterns.append([
	C() | Grep(r'(Cau|Con)\+(1Sg|4Sg|1Pl|4Pl)\+2PlO') | Inv(r'(\+TIP\+|QAR\+Sem/have\+QATE\+GE\+)') | Inv(r'(^pi\+|isumaqatigiissut.*|oqummiar)') | Inv(r'Sem/(A\+|ac\+|Lh\+|L\+|anmov|food|con|sem-c|dur|part-clo|sem-l|am|Lciv)'),
	])
S.patterns.append([
	C() | Grep(r'(Cau|Con)\+(1Sg|2Sg|4Sg|1Pl|2Pl|4Pl)\+3PlO') | Inv(r'(\+TIP\+|QAR\+Sem/have\+QATE\+GE\+)') | Inv(r'^pi\+') | Inv(r'Sem/(A\+|ac\+|Lh\+|L\+|anmov|food|con|sem-c|dur|part-clo|sem-l|am|Lciv)'),
	])

cartesian()

Qs = []
def q(sentence):
	Q = []
	for w in sentence:
		w = w.split('\t')
		Q.append(w)
	Qs.append([Q, ' '.join([w[1] for w in Q])])

for sentence in S.sentences:
	q(sentence)

for q in Qs:
	print(f'{q[1]}')

write_qs(Qs, txt=True)
