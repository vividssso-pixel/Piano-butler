% Piano Butler (16 Dec 2026): log every engraved arpeggio (wavy line) as "ARP <moment> <midi> <midi> ..." (the note
% heads it stands before, through its stems). Used by tools/rolls_of.py.
#(define pb-arp-log (open-output-file "ARPS.txt"))
#(define (pb-arp-mom g) (let ((c (ly:item-get-column g))) (if c (ly:grob-property c 'when) #f)))
#(define (pb-arp-midi h)
  (let* ((ev (ly:grob-property h 'cause)) (p (if (ly:stream-event? ev) (ly:event-property ev 'pitch) #f)))
    (if (ly:pitch? p) (+ 60 (ly:pitch-semitones p)) #f)))
#(define (pb-arp-logger g)
  (let* ((m (pb-arp-mom g)) (sa (ly:grob-object g 'stems)) (stems (if (ly:grob-array? sa) (ly:grob-array->list sa) '())))
    (if m
      (begin
        (format pb-arp-log "ARP ~a" (exact->inexact (ly:moment-main m)))
        (for-each (lambda (st)
                    (let ((ha (ly:grob-object st 'note-heads)))
                      (if (ly:grob-array? ha)
                          (for-each (lambda (h) (let ((p (pb-arp-midi h))) (if p (format pb-arp-log " ~a" p))))
                                    (ly:grob-array->list ha)))))
                  stems)
        (format pb-arp-log "\n")))))
\layout { \context { \Score \override Arpeggio.after-line-breaking = #pb-arp-logger } }
