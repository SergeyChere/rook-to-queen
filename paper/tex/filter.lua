-- Фильтр pandoc для сборки статьи в LaTeX.
--   ::: {.thm title="Теорема 4" note="..."}   → утверждение (курсив)
--   ::: {.defn title="Задача З" note="..."}    → определение (прямой шрифт)
--   ::: {.proof title="Доказательство"}        → доказательство со знаком конца
--   ::: refs                                   → список литературы (мелко, с висячим отступом)
--   ::: small                                  → блок мелким кеглем
--   `имя/файла`                                → \path{...}: перенос по косой черте и точке
--   в русской версии: десятичная запятая в формулах без пробела, неразрывный пробел перед тире
--   и после однобуквенных слов.

local is_ru = false

local function meta_pass(m)
  if m.lang and pandoc.utils.stringify(m.lang):match('^ru') then is_ru = true end
  return m
end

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

-- метка («Теорема 4.») ставится в начало первого абзаца, чтобы текст шёл в той же строке
local function prepend_inline(blocks, tex)
  local first = blocks[1]
  if first and (first.t == 'Para' or first.t == 'Plain') then
    first.content:insert(1, pandoc.RawInline('latex', tex))
  else
    blocks:insert(1, pandoc.Para({pandoc.RawInline('latex', tex)}))
  end
end

-- знак конца доказательства — в конец последнего абзаца; если доказательство кончается списком,
-- то в конец последнего пункта, а если выключной формулой, то в её строку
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

-- в списке литературы адреса и номера arXiv могут переноситься после косой черты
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
    local t = title or (is_ru and 'Доказательство' or 'Proof')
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

function Math(el)
  if is_ru then
    local t = el.text
    -- 0,54 → 0{,}54 (в списках аргументов после запятой всегда стоит пробел)
    t = t:gsub('(%d),(%d)', '%1{,}%2')
    t = t:gsub('(%d),(%d)', '%1{,}%2')
    el.text = t
  end
  return el
end

local one_letter = { ['в']=1, ['к']=1, ['с']=1, ['о']=1, ['у']=1, ['и']=1, ['а']=1, ['я']=1,
                     ['В']=1, ['К']=1, ['С']=1, ['О']=1, ['У']=1, ['И']=1, ['А']=1, ['Я']=1 }

-- слова, после которых номер не отрывается: «теорема 4», «Section 3.4», «приложении D.2»
local ref_words = {
  'раздел', 'теорем', 'таблиц', 'рис.', 'приложени', 'лемм', 'утверждени', 'следстви', 'вопрос', 'проверк',
  'Section', 'Theorem', 'Table', 'Fig.', 'Appendi', 'Lemma', 'Proposition', 'Corollary', 'question', 'check',
  'Problem', 'Definition',
}
local problem_words = { 'задач', 'Задач', 'Problem' }

local function starts_with_any(text, words)
  for _, open in ipairs({ '(', '[', '«', '“', '"' }) do     -- «(приложение B» — то же слово после скобки
    if text:sub(1, #open) == open then text = text:sub(#open + 1) end
  end
  for _, w in ipairs(words) do
    if text:sub(1, #w) == w then return true end
  end
  return false
end

-- те же слова с заглавной буквы
local ref_words_cap = {}
local upper = { ['р']='Р', ['т']='Т', ['п']='П', ['л']='Л', ['у']='У', ['с']='С', ['в']='В' }
for _, w in ipairs(ref_words) do
  ref_words_cap[#ref_words_cap + 1] = w
  local up = upper[w:sub(1, 2)]
  if up then ref_words_cap[#ref_words_cap + 1] = up .. w:sub(3) end
end

local function is_number_like(text)
  -- 4, 3.4, 2–4, D.2, A–C, F.
  return text:match('^%d') or text:match('^[A-F][%.%d,;:%)]') or text:match('^[A-F]$') or text:match('^[A-F]–')
end

-- единицы, которые не отрываются от числа: «16 ГБ», «8 vCPUs»
local units = { ['ГБ']=1, ['GB']=1, ['vCPU']=1, ['vCPUs']=1, ['мин']=1, ['min']=1, ['с']=1, ['s']=1,
                ['млн']=1, ['million']=1 }
local function is_unit(text)
  local bare = text:gsub('[%.,;:%)]+$', '')
  return units[bare] ~= nil
end

local function is_problem_name(text)
  for _, l in ipairs({ 'З', 'Д', 'И', 'B', 'C', 'E' }) do
    if text == l or (text:sub(1, #l) == l and text:sub(#l + 1):match('^[%.,;:%)]+$')) then return true end
  end
  return text:sub(1, 3) == 'CPM' or text:sub(1, 4) == 'ПК'
end

function Inlines(inl)
  local nbsp = pandoc.Str('\u{00A0}')
  for i = 1, #inl - 1 do
    local a, b = inl[i], inl[i + 1]
    local c = inl[i + 2]
    if a.t == 'Space' and b.t == 'Str' and (b.text:sub(1, 3) == '—' or b.text:sub(1, 3) == '–') then
      inl[i] = nbsp                                      -- тире не начинает строку
    elseif is_ru and a.t == 'Str' and b.t == 'Space' and one_letter[a.text] then
      inl[i + 1] = nbsp                                  -- предлог не остаётся в конце строки
    elseif a.t == 'Str' and b.t == 'Space' and #a.text <= 4 and a.text:match('^%([%w\128-\255]+%)$') then
      inl[i + 1] = nbsp                                  -- «(а)» не остаётся в конце строки
    elseif a.t == 'Str' and b.t == 'Space' and c then
      if c.t == 'Str' and ((starts_with_any(a.text, ref_words_cap) and is_number_like(c.text))
                           or (starts_with_any(a.text, problem_words) and is_problem_name(c.text))) then
        inl[i + 1] = nbsp                                -- номер не отрывается от слова
      elseif c.t == 'Math' and starts_with_any(a.text, problem_words) and #c.text < 20 then
        inl[i + 1] = nbsp
      elseif c.t == 'Str' and a.text:match('^%d[%d%.,]*$') and is_unit(c.text) then
        inl[i + 1] = nbsp                                -- единица не отрывается от числа
      elseif c.t == 'Str' and c.text:sub(1, 1) == '%' and a.text:match('%d$') then
        inl[i + 1] = nbsp                                -- знак процента не отрывается от числа («14 %»)
      end
    end
  end
  return inl
end

return { { Meta = meta_pass }, { Div = Div, Code = Code, Math = Math, Inlines = Inlines } }
