% Piano Butler (16 Dec 2026): log every engraved tie as "TIE <left moment> <right moment> <midi> <staff>".
% Moments are LilyPond's whole-note positions of the two tied note heads. Used by tools/tie_check.py.
#(define pb-tie-log (open-output-file "TIES.txt"))
#(define (pb-head-mom g) (let ((c (ly:item-get-column g))) (if c (ly:grob-property c 'when) #f)))
#(define (pb-head-midi g)
  (let* ((ev (ly:grob-property g 'cause)) (p (if (ly:stream-event? ev) (ly:event-property ev 'pitch) #f)))
    (if (ly:pitch? p) (+ 60 (ly:pitch-semitones p)) #f)))
#(define (pb-tie-logger g)
  (let* ((o (or (ly:grob-original g) g))
         (l (ly:spanner-bound o LEFT)) (r (ly:spanner-bound o RIGHT)))
    (if (and (grob::has-interface l 'note-head-interface) (grob::has-interface r 'note-head-interface))
      (let ((ml (pb-head-mom l)) (mr (pb-head-mom r)) (p (pb-head-midi l)) (pr (pb-head-midi r)))
        (if (and ml mr p)
          (format pb-tie-log "TIE ~a ~a ~a ~a\n" (exact->inexact (ly:moment-main ml)) (exact->inexact (ly:moment-main mr)) p (or pr -1)))))))
\layout { \context { \Score \override Tie.after-line-breaking = #pb-tie-logger } }
