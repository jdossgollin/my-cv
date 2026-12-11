// Grants and Contracts
= Sponsored Research

#block(below: 1em, sticky: true, emph[Amounts reflect Rice portion for collaborative grants and subawards; total amount for direct awards.])

((* macro grant(i) *))
((* set collab_str = i.collaborators | format_collaborators(i.my_role) *))
#entry[(((i.my_role | escape_typst))), (((i.sponsor | escape_typst)))((* if i.program *)) -- ((( i.program | escape_typst)))((* endif *)). #emph[(((i.title | escape_typst)))]((* if collab_str *)) ((( collab_str | escape_typst)))((* endif *)).((* if i.number and i.number != "null" *)) No.~(((i.number | escape_typst))).((* endif *))((* if i.in_kind *)) (in-kind)((* elif i.total_award *))((* if i.subaward_from *)) (Full grant \$((( "{:,}".format(i.total_project | int) ))). Subaward \$((( "{:,}".format(i.total_award | int) ))))((* else *)) (\$((( "{:,}".format(i.total_award | int) ))))((* endif *))((* endif *))][((* if i.start == i.end *))(((i.start)))((* else *))(((i.start)))--(((i.end)))((* endif *))]
((* endmacro *))

((* for status, label in [("active", "Active"), ("complete", "Completed")] *))
((* set grants = data.grants_contracts.proposals | selectattr("status", "equalto", status) | sort(attribute="end", reverse=True) | sort(attribute="start", reverse=True) | list *))
== (((label)))

#block(below: 0.8em, sticky: true, emph[Total of amounts listed: \$((( "{:,}".format(grants | sum_awards) ))).])

((* for i in grants *))
((( grant(i) )))
((* endfor *))
((* endfor *))
