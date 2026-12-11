// Presentations
= Presentations

== Invited Talks

((* for i in data.invited_talks | rejectattr("title", "equalto", "Panelist") | sort(attribute="date", reverse=True) *))
#entry["(((i.title | escape_typst)))". ((* if i.event *))(((i.event | escape_typst))), ((* endif *))#strong[(((i.org | escape_typst)))]((* if i.location *)), (((i.location))).((* else *)).((* endif *))][(((i.date | extract_year)))]
((* endfor *))

== Panels

((* set panels = (data.invited_talks | selectattr("title", "equalto", "Panelist") | list) + (data.workshop_presentations | selectattr("format", "equalto", "Panel") | list) *))
((* for i in panels | sort(attribute="date", reverse=True) *))
((* if i.format == "Panel" *))
#entry[Panelist, "(((i.title | escape_typst)))". #strong[(((i.event | escape_typst)))]((* if i.org *)), #emph[(((i.org | escape_typst)))]((* endif *)), (((i.location))).][(((i.date | extract_year)))]
((* else *))
#entry[Panelist, "(((i.event | escape_typst)))". #strong[(((i.org | escape_typst)))]((* if i.location *)), (((i.location)))((* endif *)).][(((i.date | extract_year)))]
((* endif *))
((* endfor *))

== Conference and Workshop Presentations

((* for i in data.workshop_presentations | rejectattr("format", "equalto", "Panel") | sort(attribute="date", reverse=True) *))
((* if i.presenter == "James Doss-Gollin" *))
#entry["(((i.title | escape_typst)))". #strong[(((i.event | escape_typst)))]((* if i.org *)), #emph[(((i.org | escape_typst)))]((* endif *)), (((i.location)))((* if i.format *)) \[#emph[(((i.format)))]\]((* endif *)).][(((i.date | extract_year)))]
((* endif *))
((* endfor *))

== Advisee Conference and Workshop Presentations

((* for i in data.workshop_presentations | sort(attribute="date", reverse=True) *))
((* if i.presenter != "James Doss-Gollin" *))
#entry[#advisee[(((i.presenter | escape_typst)))]: "(((i.title | escape_typst)))". #strong[(((i.event | escape_typst)))]((* if i.org *)), #emph[(((i.org | escape_typst)))]((* endif *)), (((i.location)))((* if i.format *)) \[#emph[(((i.format)))]\]((* endif *)).][(((i.date | extract_year)))]
((* endif *))
((* endfor *))
