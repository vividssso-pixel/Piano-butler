"""One voice per sentence (Director's note 15 Dec 13:17; her 13:15 "논레가토 레가토 발음할 때 사람이 바껴서 되게 어색한데 ...
버틀러랑 나눠져 있어"). The book's audio.py says every Italian word of IT_WORDS in a separate Italian voice (Nicola / Sara,
her 10 Nov rule for stand-alone term pronunciations). Inside a sentence that switch sounds like a second person, so for these
series the speaker says the whole sentence in his or her own voice: the en-gb text is turned into phonemes as usual, and
each term below is put in with an Italian pronunciation written in the same voice's phoneme set (Kokoro / misaki IPA).
The printed line keeps its spelling; nothing else in audio.py changes (other chapters are not rebuilt).
Use: import onevoice; onevoice.install(A) after `import audio as A`."""
import re, numpy as np
# Italian pronunciations in the speaker's own voice (stress marked; single r tapped). Checked against Wiktionary's Italian IPA:
# legato /leˈɡa.to/, pianoforte /ˌpjanoˈfɔr.te/, senza /ˈsɛn.tsa/, sordino /sorˈdi.no/, sostenuto /so.steˈnu.to/,
# rubato /ruˈba.to/, una corda /ˈu.na ˈkɔr.da/, non /non/ (Italian), trillo /ˈtril.lo/.
TERMS = [('non legato', 'nˈon leɡˈaːto'), ('legato', 'leɡˈaːto'), ('pianoforte', 'pjˌanofˈɔɾte'), ('senza sordino', 'sˈɛntsa soɾdˈiːno'),
         ('sostenuto', 'sostenˈuːto'), ('rubato', 'ɾubˈaːto'), ('una corda', 'ˈuːna kˈɔɾda'), ('trillo', 'tɾˈillo')]
RX = re.compile(r'\b(' + '|'.join(re.escape(t) for t, _ in TERMS) + r')\b', re.I)
IPA = {t: p for t, p in TERMS}

def install(A):
    def phon(text):
        segs = []; pos = 0
        for m in RX.finditer(text):
            segs.append((False, text[pos:m.start()])); segs.append((True, m.group(1))); pos = m.end()
        segs.append((False, text[pos:]))
        out = []
        for is_term, seg in segs:
            if is_term: out.append(IPA[seg.lower()]); continue
            if not seg.strip(): continue
            ph = A._phfix(seg, A.K.tokenizer.phonemize(seg, 'en-gb')).strip()
            lead = seg.lstrip()[0]
            if lead in ',.;:!?' and out:   # the comma after a term stays with it
                out[-1] += lead; ph = ph[1:].strip() if ph[:1] == lead else ph
            if ph: out.append(ph)
        return ' '.join(out)
    def say(who, text):
        text = A._fixA(text.replace('⟨', '').replace('⟩', ''))
        text = re.sub(r'\b([B-G])s\b', r"\1's", text)
        text = A._sayas(text)
        v, sp = A.VOICE[who]
        a, sr = A.K.create(phon(text), voice=v, speed=sp, lang='en-gb', is_phonemes=True); a = np.asarray(a, dtype=np.float32)
        if who in A.SHIFT: a = A.lower(a, A.SHIFT[who])
        return a
    A.say = say
    A.onevoice_phon = phon
    return A
