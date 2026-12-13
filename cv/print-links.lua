-- Keep contact links in printable and editable formats.
function Link(link)
  local target = link.target
  if target:match("^mailto:") or target:match("^tel:") or
     target == "https://manena.info" or target == "https://manena.info/" then
    return link
  end
  return link.content
end
