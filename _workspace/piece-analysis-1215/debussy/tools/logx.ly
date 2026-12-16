% Piano Butler (16 Dec 2026): log, after line breaking, the system-relative x of bar lines, note heads (with pitch and
% spelling), clefs, keys and time signatures, so our engraving can be cut at its own bar lines and beats.
#(define pb-log (open-output-file "POS.txt"))
#(define (pb-mom g) (let ((c (ly:item-get-column g))) (if c (ly:grob-property c 'when) #f)))
#(define (pb-sys-id sys) (let ((l (ly:spanner-bound sys LEFT))) (ly:moment-main (ly:grob-property l 'when))))
#(define (pb-pitch g)
  (let* ((ev (ly:grob-property g 'cause)) (p (if (ly:stream-event? ev) (ly:event-property ev 'pitch) #f)))
    (if (ly:pitch? p)
        (format #f "~a ~a ~a" (+ 60 (ly:pitch-semitones p)) (ly:pitch-notename p) (exact->inexact (ly:pitch-alteration p)))
        "")))
#(define (pb-logger kind)
  (lambda (g)
    (let* ((sys (ly:grob-system g)) (m (pb-mom g)))
      (if (and sys m)
        (let ((x (ly:grob-relative-coordinate g sys X)) (ext (ly:grob-extent g sys X)))
          (format pb-log "~a ~a ~a ~a ~a ~a ~a\n" kind (exact->inexact (pb-sys-id sys)) (exact->inexact (ly:moment-main m))
             (exact->inexact (ly:moment-grace m)) (car ext) (cdr ext) (if (equal? kind "NOTE") (pb-pitch g) "")))))))
\layout {
  \context { \Score
    \override BarLine.after-line-breaking = #(pb-logger "BAR")
    \override NoteHead.after-line-breaking = #(pb-logger "NOTE")
    \override Clef.after-line-breaking = #(pb-logger "CLEF")
    \override TimeSignature.after-line-breaking = #(pb-logger "TIME")
    \override KeySignature.after-line-breaking = #(pb-logger "KEY")
  }
}
