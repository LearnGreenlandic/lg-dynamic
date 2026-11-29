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
	C() | Grep(r'^(akuere|asa|ator|eqqaama|eqqarsatigǝ|ilagǝ|ilassi|ilinniartip|isigǝ|nalu|nuannarǝ|paarǝ|paasi|taku|tusar).*(2Sg|4Sg|2Pl|4Pl)\+1SgO') | Inv(r'(VALLAAR|TURUJUSSUU|TAR|SSAQ|NNGUR|TIP|RIIR|TAQ|LIR|NIKUU|NIAR|LLUAR|LLUINNAR|GUNNAAR|GIARTUR|QQAAR|NIRU|QE)'),
	])
S.patterns.append([
	C() | Grep(r'^(akuere|asa|ator|eqqaama|eqqarsatigǝ|ilagǝ|ilassi|ilinniartip|isigǝ|nalu|nuannarǝ|paarǝ|paasi|taku|tusar).*(1Sg|4Sg|1Pl|4Pl)\+2SgO') | Inv(r'(VALLAAR|TURUJUSSUU|TAR|SSAQ|NNGUR|TIP|RIIR|TAQ|LIR|NIKUU|NIAR|LLUAR|LLUINNAR|GUNNAAR|GIARTUR|QQAAR|NIRU|QE)'),
	])
S.patterns.append([
	C() | Grep(r'^(akuere|asa|ator|eqqaama|eqqarsatigǝ|ilagǝ|ilassi|ilinniartip|isigǝ|nalu|nuannarǝ|paarǝ|paasi|taku|tusar).*(Con|Cau)\+(1Sg|2Sg|4Sg|1Pl|2Pl|4Pl)\+3SgO') | Inv(r'(VALLAAR|TURUJUSSUU|TAR|SSAQ|NNGUR|TIP|RIIR|TAQ|LIR|NIKUU|NIAR|LLUAR|LLUINNAR|GUNNAAR|GIARTUR|QQAAR|NIRU|QE)'),
	])
S.patterns.append([
	C() | Grep(r'^(akuere|asa|ator|eqqaama|eqqarsatigǝ|ilagǝ|ilassi|ilinniartip|isigǝ|nalu|nuannarǝ|paarǝ|paasi|taku|tusar).*(2Sg|4Sg|2Pl|4Pl)\+1PlO') | Inv(r'(VALLAAR|TURUJUSSUU|TAR|SSAQ|NNGUR|TIP|RIIR|TAQ|LIR|NIKUU|NIAR|LLUAR|LLUINNAR|GUNNAAR|GIARTUR|QQAAR|NIRU|QE)'),
	])
S.patterns.append([
	C() | Grep(r'^(akuere|asa|ator|eqqaama|eqqarsatigǝ|ilagǝ|ilassi|ilinniartip|isigǝ|nalu|nuannarǝ|paarǝ|paasi|taku|tusar).*(1Sg|4Sg|1Pl|4Pl)\+2PlO') | Inv(r'(VALLAAR|TURUJUSSUU|TAR|SSAQ|NNGUR|TIP|RIIR|TAQ|LIR|NIKUU|NIAR|LLUAR|LLUINNAR|GUNNAAR|GIARTUR|QQAAR|NIRU|QE)'),
	])
S.patterns.append([
	C() | Grep(r'^(akuere|asa|ator|eqqaama|eqqarsatigǝ|ilagǝ|ilassi|ilinniartip|isigǝ|nalu|nuannarǝ|paarǝ|paasi|taku|tusar).*(Con|Cau)\+(1Sg|2Sg|4Sg|1Pl|2Pl|4Pl)\+3PlO') | Inv(r'(VALLAAR|TURUJUSSUU|TAR|SSAQ|NNGUR|TIP|RIIR|TAQ|LIR|NIKUU|NIAR|LLUAR|LLUINNAR|GUNNAAR|GIARTUR|QQAAR|NIRU|QE)'),
	])
S.patterns.append([
	C() | Grep(r'^(akuere|asa|ator|eqqaama|eqqarsatigǝ|ilagǝ|ilassi|ilinniartip|isigǝ|nalu|nuannarǝ|paarǝ|paasi|taku|tusar).*Par\+(3Sg|3Pl)\+(1SgO|2SgO|1PlO|2PlO)') | Inv(r'(VALLAAR|TURUJUSSUU|TAR|SSAQ|NNGUR|TIP|RIIR|TAQ|LIR|NIKUU|NIAR|LLUAR|LLUINNAR|GUNNAAR|GIARTUR|QQAAR|NIRU|QE)'),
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
