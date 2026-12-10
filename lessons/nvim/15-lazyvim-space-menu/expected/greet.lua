-- Lesson 15 (LazyVim): the Space menu, comments and formatting
-- 1. Press Space and wait: a menu (which-key) shows every command group.
--    Explore it: Space c = code, Space f = files, Space s = search. Esc closes it.
-- 2. Comment out the print('debug') line: cursor on it, then gcc.
-- 3. Format the file: Space c f. The messy spacing below gets tidied.
--    (LazyVim also formats automatically when you save.)
-- Then :wq
-- ------------------------------------------------------------

local function greet(name)
  local msg = "Hello, " .. name
  -- print('debug')
  return msg
end

local M = { greet = greet, version = "1.0" }
return M
