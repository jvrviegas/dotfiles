-- Fjordfire — cool fjord slate with hearth-amber accents.
vim.cmd('highlight clear')
vim.o.background = 'dark'
vim.o.termguicolors = true
vim.g.colors_name = 'fjordfire'

local c = {
  bg = '#101A20', panel = '#192830', selection = '#304953', muted = '#9CAFB3',
  fg = '#E9E0CD', silver = '#C7CBC2', red = '#ED8E85', green = '#A6C18D',
  yellow = '#E9AC62', blue = '#8BCBDA', purple = '#C1ADD5', cyan = '#81BEB1',
  peach = '#E9AC62',
}
local function hl(name, value) vim.api.nvim_set_hl(0, name, value) end
local groups = {
  Normal = { fg = c.fg, bg = c.bg }, NormalNC = { fg = c.fg, bg = c.bg },
  NormalFloat = { fg = c.fg, bg = c.panel }, FloatBorder = { fg = c.muted, bg = c.panel },
  FloatTitle = { fg = c.silver, bg = c.panel, bold = true },
  SignColumn = { bg = c.bg }, LineNr = { fg = c.muted }, CursorLineNr = { fg = c.yellow, bold = true },
  CursorLine = { bg = c.panel }, CursorColumn = { bg = c.panel },
  Cursor = { fg = c.bg, bg = c.peach }, ColorColumn = { bg = c.panel },
  Visual = { fg = '#F6F0E3', bg = c.selection }, Search = { fg = c.fg, bg = c.selection },
  IncSearch = { fg = c.bg, bg = c.silver }, CurSearch = { fg = c.bg, bg = c.silver },
  MatchParen = { fg = c.silver, bg = c.selection, bold = true },
  WinSeparator = { fg = c.selection }, NonText = { fg = '#526A74' },
  Whitespace = { fg = '#526A74' }, EndOfBuffer = { fg = c.bg },
  Folded = { fg = c.muted, bg = c.panel }, FoldColumn = { fg = c.muted, bg = c.bg },
  StatusLine = { fg = c.fg, bg = c.panel }, StatusLineNC = { fg = c.muted, bg = c.bg },
  TabLine = { fg = c.muted, bg = c.panel }, TabLineSel = { fg = c.bg, bg = c.silver },
  TabLineFill = { bg = c.bg }, Pmenu = { fg = c.fg, bg = c.panel },
  PmenuSel = { fg = '#F6F0E3', bg = c.selection, bold = true }, PmenuSbar = { bg = c.selection }, PmenuThumb = { bg = c.muted },
  Comment = { fg = c.muted, italic = true }, Constant = { fg = c.cyan }, String = { fg = c.green },
  Character = { fg = c.green }, Number = { fg = c.peach }, Boolean = { fg = c.peach, bold = true },
  Identifier = { fg = c.fg }, Function = { fg = c.blue, bold = true },
  Statement = { fg = c.purple, bold = true }, Keyword = { fg = c.purple, bold = true },
  Operator = { fg = c.silver }, PreProc = { fg = c.purple }, Type = { fg = c.yellow, bold = true },
  Special = { fg = c.cyan }, Delimiter = { fg = c.silver },
  Todo = { fg = c.yellow, bg = c.panel, bold = true }, Error = { fg = c.red },
  ErrorMsg = { fg = c.red }, WarningMsg = { fg = c.yellow }, Directory = { fg = c.blue, bold = true },
  Title = { fg = c.yellow, bold = true }, Underlined = { fg = c.blue, underline = true }, MoreMsg = { fg = c.green }, Question = { fg = c.cyan },
  ObsidianParameter = { fg = c.cyan }, ObsidianProperty = { fg = c.silver },
  ObsidianInlineCode = { fg = c.cyan, bg = c.panel },
  ObsidianCodeBlock = { fg = c.fg, bg = c.panel },
  ObsidianListMarker = { fg = c.yellow, bold = true },
  ObsidianStrong = { fg = c.fg, bold = true }, ObsidianEmphasis = { fg = c.cyan, italic = true },
  ObsidianQuote = { fg = c.muted, italic = true },
  DiffAdd = { bg = '#18251D' }, DiffChange = { bg = '#1B252D' },
  DiffDelete = { fg = c.red, bg = '#2C1B1D' }, DiffText = { bg = '#303C45' },
  TelescopeNormal = { fg = c.fg, bg = c.panel }, TelescopeBorder = { fg = c.muted, bg = c.panel },
  TelescopeSelection = { fg = '#F6F0E3', bg = c.selection, bold = true }, TelescopeMatching = { fg = c.silver, bold = true },
  TelescopePromptTitle = { fg = c.bg, bg = c.silver },
  NeoTreeNormal = { fg = c.fg, bg = c.panel }, NeoTreeNormalNC = { fg = c.fg, bg = c.panel },
  NeoTreeDirectoryName = { fg = c.blue, bold = true }, NeoTreeDirectoryIcon = { fg = c.blue },
  NeoTreeRootName = { fg = c.yellow, bold = true },
  NeoTreeFileName = { fg = c.fg }, NeoTreeFileNameOpened = { fg = c.cyan, bold = true },
  NeoTreeCursorLine = { fg = '#F6F0E3', bg = '#304953', bold = true },
  NeoTreeGitAdded = { fg = c.green }, NeoTreeGitModified = { fg = c.yellow },
  NeoTreeGitDeleted = { fg = c.red }, NeoTreeGitConflict = { fg = c.red, bold = true },
  NeoTreeGitUntracked = { fg = c.cyan }, NeoTreeGitUnstaged = { fg = c.yellow },
  NeoTreeGitStaged = { fg = c.green }, NeoTreeGitIgnored = { fg = c.muted },
  NeoTreeIndentMarker = { fg = '#526A74' }, NeoTreeWinSeparator = { fg = c.selection },
  NeoTreeEndOfBuffer = { fg = c.panel, bg = c.panel },
  GitSignsAdd = { fg = c.green }, GitSignsChange = { fg = c.blue }, GitSignsDelete = { fg = c.red },
}
-- Let terminal transparency show through surfaces; retain selection, cursor,
-- diff and statusline backgrounds for contrast.
for _, name in ipairs({
  'Normal', 'NormalNC', 'NormalFloat', 'FloatBorder', 'FloatTitle',
  'SignColumn', 'FoldColumn', 'EndOfBuffer', 'TabLineFill',
  'TelescopeNormal', 'TelescopeBorder', 'NeoTreeNormal', 'NeoTreeNormalNC',
  'NeoTreeEndOfBuffer', 'Pmenu',
}) do
  groups[name].bg = nil
end
for name, value in pairs(groups) do hl(name, value) end
for kind, color in pairs({ Error = c.red, Warn = c.yellow, Info = c.blue, Hint = c.cyan, Ok = c.green }) do
  hl('Diagnostic' .. kind, { fg = color })
  hl('DiagnosticSign' .. kind, { fg = color })
  hl('DiagnosticVirtualText' .. kind, { fg = color, bg = c.panel })
  hl('DiagnosticUnderline' .. kind, { sp = color, undercurl = true })
end
local links = {
  ['@comment'] = 'Comment', ['@string'] = 'String', ['@number'] = 'Number',
  ['@boolean'] = 'Boolean', ['@constant'] = 'Constant', ['@constant.builtin'] = 'Constant',
  ['@variable'] = 'Identifier', ['@variable.builtin'] = 'Special', ['@variable.parameter'] = 'ObsidianParameter',
  ['@variable.member'] = 'ObsidianProperty',
  ['@function'] = 'Function', ['@function.call'] = 'Function', ['@function.builtin'] = 'Function',
  ['@function.method'] = 'Function', ['@function.method.call'] = 'Function',
  ['@keyword'] = 'Keyword', ['@operator'] = 'Operator', ['@type'] = 'Type',
  ['@type.builtin'] = 'Type', ['@property'] = 'ObsidianProperty', ['@tag'] = 'Type',
  ['@tag.attribute'] = 'ObsidianParameter', ['@tag.delimiter'] = 'Delimiter',
  ['@punctuation'] = 'Delimiter', ['@markup.heading'] = 'Title', ['@markup.link'] = 'Underlined',
  ['@markup.link.label'] = 'Underlined', ['@markup.link.url'] = 'Underlined',
  ['@markup.raw'] = 'ObsidianInlineCode', ['@markup.raw.block'] = 'ObsidianCodeBlock',
  ['@markup.list'] = 'ObsidianListMarker', ['@markup.strong'] = 'ObsidianStrong',
  ['@markup.italic'] = 'ObsidianEmphasis', ['@markup.quote'] = 'ObsidianQuote',
  markdownH1 = 'Title', markdownH2 = 'Title', markdownH3 = 'Title',
  markdownH4 = 'Title', markdownH5 = 'Title', markdownH6 = 'Title',
  markdownHeadingDelimiter = 'Title', markdownCode = 'ObsidianInlineCode',
  markdownCodeBlock = 'ObsidianCodeBlock', markdownCodeDelimiter = 'Delimiter',
  markdownUrl = 'Underlined', markdownLinkText = 'Underlined', markdownListMarker = 'ObsidianListMarker',
  ['@lsp.type.variable'] = 'Identifier', ['@lsp.type.parameter'] = 'ObsidianParameter',
  ['@lsp.type.property'] = 'ObsidianProperty', ['@lsp.type.function'] = 'Function', ['@lsp.type.method'] = 'Function',
  ['@lsp.type.class'] = 'Type', ['@lsp.type.interface'] = 'Type', ['@lsp.type.enum'] = 'Type',
  LspReferenceText = 'Visual', LspReferenceRead = 'Visual', LspReferenceWrite = 'Visual',
}
for name, target in pairs(links) do hl(name, { link = target }) end
local ansi = { '#192830', c.red, c.green, c.yellow, c.blue, c.purple, c.cyan, '#C7CBC2',
  '#7A9199', '#F9ACA5', '#C4D8AD', '#F4C987', '#B7E0EA', '#DAC8EC', '#A9D9CF', '#F6F0E3' }
for i, color in ipairs(ansi) do vim.g['terminal_color_' .. (i - 1)] = color end
