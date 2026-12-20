-- pandoc filter for building the paper in LaTeX.
--   ::: {.thm title="Theorem 4" note="..."}   → statement (italic)
--   ::: {.defn title="Problem B" note="..."}  → definition (upright)
--   ::: {.proof title="Proof"}                → proof with an end mark
--   ::: refs                                  → reference list (small type, hanging indent)
--   ::: small                                 → a block in small type
--   `file/name`                               → \path{...}: line breaks at slashes and dots
--   non-breaking spaces before dashes, between a reference word and its number ("Theorem 4"),
--   between a number and its unit, and before a percent sign.

local function raw(s) return pandoc.RawBlock('latex', s) end

local function wrap(el, open, close)
  local out = pandoc.List({raw(open)})
  out:extend(el.content)
  out:insert(raw(close))
  return out
end

local function tex_escape(s)
  return (s:gsub('([%%#&_])', '\\%1'))
end

-- the label ("Theorem 4.") goes at the start of the first paragraph, so that the text continues on the same line
local function prepend_inline(blocks, tex)
  local first = blocks[1]
  if first and (first.t == 'Para' or first.t == 'Plain') then
    first.content:insert(1, pandoc.RawInline('latex', tex))
  else
    blocks:insert(1, pandoc.Para({pandoc.RawInline('latex', tex)}))
  end
end

-- the end mark of a proof goes at the end of the last paragraph; if the proof ends with a list,
-- at the end of its last item, and if it ends with a displayed formula, on the line of that formula
local function append_inline(blocks, tex)
  local last = blocks[#blocks]
  if last and (last.t == 'Para' or last.t == 'Plain') then
    local tail = last.content[#last.content]
    if tail and tail.t == 'Math' and tail.mathtype == 'DisplayMath' then
      tail.text = tail.text .. '\\tag*{\\qedmark}'
    else
      last.content:insert(pandoc.RawInline('latex', tex))
    end
  elseif last and (last.t == 'OrderedList' or last.t == 'BulletList') and #last.content > 0 then
    append_inline(last.content[#last.content], tex)
  else
    blocks:insert(pandoc.Para({pandoc.RawInline('latex', '\\noindent' .. tex)}))
  end
end

-- in the reference list, addresses and arXiv numbers may break after a slash
local function tex_escape_all(s)
  local map = { ['\\'] = '\\textbackslash{}', ['{'] = '\\{', ['}'] = '\\}', ['%'] = '\\%', ['#'] = '\\#',
                ['&'] = '\\&', ['_'] = '\\_', ['^'] = '\\^{}', ['~'] = '\\textasciitilde{}', ['$'] = '\\$' }
  return (s:gsub('[\\{}%%#&_%^~%$]', map))
end

local function breakable_slashes(el)
  return el:walk({ Str = function(str)
    if str.text:find('/', 1, true) then
      local t = tex_escape_all(str.text):gsub('/', '/\\allowbreak{}')
      return pandoc.RawInline('latex', t)
    end
  end })
end

function Div(el)
  local title = el.attributes['title']
  local note = el.attributes['note']
  local opt = note and ('[' .. tex_escape(note) .. ']') or ''
  if el.classes:includes('thm') or el.classes:includes('defn') then
    prepend_inline(el.content, '\\stmtlabel' .. opt .. '{' .. tex_escape(title or '') .. '}')
    local env = el.classes:includes('thm') and 'stmtenv' or 'defnenv'
    return wrap(el, '\\begin{' .. env .. '}', '\\end{' .. env .. '}')
  elseif el.classes:includes('proof') then
    local t = title or 'Proof'
    prepend_inline(el.content, '\\prflabel{' .. tex_escape(t) .. '}')
    append_inline(el.content, '\\prfqed')
    return wrap(el, '\\begin{prfenv}', '\\end{prfenv}')
  elseif el.classes:includes('refs') then
    return wrap(breakable_slashes(el), '\\begin{refs}', '\\end{refs}')
  elseif el.classes:includes('small') then
    return wrap(el, '\\begin{smalltext}', '\\end{smalltext}')
  end
end

function Code(el)
  if el.text:match('[{}\\%%#^~]') then return nil end
  return pandoc.RawInline('latex', '\\protect\\path{' .. el.text .. '}')
end

-- words after which a number is not separated: "Theorem 4", "Section 3.4", "Appendix D.2"
local ref_words = {
  'Section', 'Theorem', 'Table', 'Fig.', 'Appendi', 'Lemma', 'Proposition', 'Corollary', 'question', 'check',
  'Problem', 'Definition',
}
local problem_words = { 'Problem' }

local function starts_with_any(text, words)
  for _, open in ipairs({ '(', '[', '«', '“', '"' }) do     -- "(Appendix B": the same word after a bracket
    if text:sub(1, #open) == open then text = text:sub(#open + 1) end
  end
  for _, w in ipairs(words) do
    if text:sub(1, #w) == w then return true end
  end
  return false
end

local function is_number_like(text)
  -- 4, 3.4, 2–4, D.2, A–C, F.
  return text:match('^%d') or text:match('^[A-F][%.%d,;:%)]') or text:match('^[A-F]$') or text:match('^[A-F]–')
end

-- units that are not separated from their number: "16 GB", "8 vCPUs"
local units = { ['GB']=1, ['vCPU']=1, ['vCPUs']=1, ['min']=1, ['s']=1, ['million']=1 }
local function is_unit(text)
  local bare = text:gsub('[%.,;:%)]+$', '')
  return units[bare] ~= nil
end

local function is_problem_name(text)
  for _, l in ipairs({ 'B', 'C', 'E' }) do
    if text == l or (text:sub(1, #l) == l and text:sub(#l + 1):match('^[%.,;:%)]+$')) then return true end
  end
  return text:sub(1, 3) == 'CPM'
end

function Inlines(inl)
  local nbsp = pandoc.Str('\u{00A0}')
  for i = 1, #inl - 1 do
    local a, b = inl[i], inl[i + 1]
    local c = inl[i + 2]
    if a.t == 'Space' and b.t == 'Str' and (b.text:sub(1, 3) == '—' or b.text:sub(1, 3) == '–') then
      inl[i] = nbsp                                      -- a dash does not start a line
    elseif a.t == 'Str' and b.t == 'Space' and #a.text <= 4 and a.text:match('^%([%w\128-\255]+%)$') then
      inl[i + 1] = nbsp                                  -- "(a)" does not stay at the end of a line
    elseif a.t == 'Str' and b.t == 'Space' and c then
      if c.t == 'Str' and ((starts_with_any(a.text, ref_words) and is_number_like(c.text))
                           or (starts_with_any(a.text, problem_words) and is_problem_name(c.text))) then
        inl[i + 1] = nbsp                                -- a number is not separated from its word
      elseif c.t == 'Math' and starts_with_any(a.text, problem_words) and #c.text < 20 then
        inl[i + 1] = nbsp
      elseif c.t == 'Str' and a.text:match('^%d[%d%.,]*$') and is_unit(c.text) then
        inl[i + 1] = nbsp                                -- a unit is not separated from its number
      elseif c.t == 'Str' and c.text:sub(1, 1) == '%' and a.text:match('%d$') then
        inl[i + 1] = nbsp                                -- a percent sign is not separated from its number ("14 %")
      end
    end
  end
  return inl
end

return { { Div = Div, Code = Code, Inlines = Inlines } }
