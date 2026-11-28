"""Convert British spellings in the content files to American (user rule). Run once; idempotent."""
import re, sys
from pathlib import Path
PAIRS = """colour color|colours colors|coloured colored|favourite favorite|favourites favorites|neighbour neighbor|neighbours neighbors|neighbourhood neighborhood|neighbourhoods neighborhoods|
behaviour behavior|behaviours behaviors|labour labor|humour humor|honour honor|harbour harbor|flavour flavor|flavours flavors|rumour rumor|odour odor|vapour vapor|
centre center|centres centers|metre meter|metres meters|kilometre kilometer|kilometres kilometers|litre liter|litres liters|fibre fiber|fibres fibers|theatre theater|
programme program|programmes programs|catalogue catalog|grey gray|tyre tire|tyres tires|jewellery jewelry|travelling traveling|travelled traveled|traveller traveler|travellers travelers|
cancelled canceled|labelled labeled|modelling modeling|enrol enroll|enrols enrolls|enrolment enrollment|practise practice|practising practicing|
organise organize|organised organized|organisers organizers|organiser organizer|organisation organization|organisations organizations|organising organizing|
realise realize|realised realized|recognise recognize|recognised recognized|summarise summarize|summarising summarizing|analyse analyze|analysed analyzed|
modernised modernized|criticise criticize|criticising criticizing|criticised criticized|popularised popularized|minimise minimize|prioritise prioritize|
specialise specialize|specialised specialized|emphasise emphasize|apologise apologize|ageing aging|maths math|defence defense|licence license|aeroplane airplane|
mould mold|endeavour endeavor|catalogue catalog|pyjamas pajamas|cheque check|recognising recognizing|realising realizing|utilise utilize|memorise memorize|
whilst while|aluminium aluminum|sceptical skeptical|draught draft|skilful skillful|fulfil fulfill|instalment installment|storey story|storeys stories"""
MAP = {}
for p in PAIRS.replace("\n", "").split("|"):
    b, a = p.split()
    MAP[b] = a
def conv(text):
    def rep(m):
        w = m.group(0); low = w.lower()
        a = MAP[low]
        return a.upper() if w.isupper() else (a[0].upper() + a[1:] if w[0].isupper() else a)
    pat = re.compile(r"\b(" + "|".join(sorted(MAP, key=len, reverse=True)) + r")\b", re.I)
    return pat.sub(rep, text)
if __name__ == "__main__":
    for f in sys.argv[1:]:
        p = Path(f); t = p.read_text(encoding="utf-8"); n = conv(t)
        if n != t: p.write_text(n, encoding="utf-8"); print("converted", f)
