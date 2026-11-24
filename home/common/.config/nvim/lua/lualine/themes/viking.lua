local bg, panel, fg, silver = '#101A20', '#192830', '#E9E0CD', '#E9AC62'
local function mode(accent)
  return {
    a = { fg = bg, bg = accent, gui = 'bold' },
    b = { fg = silver, bg = '#243740' },
    c = { fg = fg, bg = panel },
  }
end
return {
  normal = mode('#E9AC62'), insert = mode('#A6C18D'), visual = mode('#C1ADD5'),
  replace = mode('#ED8E85'), command = mode('#E9AC62'), terminal = mode('#81BEB1'),
  inactive = { a = { fg = '#9CAFB3', bg = bg }, b = { fg = '#9CAFB3', bg = bg },
    c = { fg = '#9CAFB3', bg = bg } },
}
