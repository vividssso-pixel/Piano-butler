# practise.html: a held Metronome card after the Ear training card (her 12 Dec 18:12-18:29), hidden like it until her look.
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
a = '<span class="go">Start listening →</span></div></a>\n'
assert s.count(a) == 1
card = ('  <!-- Metronome: held until her look (her 12 Dec 18:12-18:29). To open: remove the hidden attribute below. -->\n'
        '  <a class="item" hidden data-held data-tool="metronome" href="/drills.html?tool=metronome&amp;site=1&amp;from=practise"><img src="/printables/img/metronome.jpg" alt="The metronome: tempo, time signature and the beats of the bar" width="600" height="450" loading="lazy"><div><div class="k">On screen · any tempo</div><h2>Metronome</h2><p>Any tempo and time signature; counts by click or by voice, even your own.</p><span class="go">Open the metronome →</span></div></a>\n')
s = s.replace(a, a + card)
open(p, 'w', encoding='utf-8').write(s); print('ok')
