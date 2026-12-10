-- Lesson 18 (LazyVim): code navigation with the language server (LSP)
-- 1. Put the cursor on calc_total in a print(...) line below and press gd
--    (go to definition). It jumps into cart.lua. Ctrl-o jumps back.
-- 2. In cart.lua, put the cursor on the function name calc_total and press
--    Space c r (rename). Type  cart_total  and Enter. Every use updates,
--    in both files. Save all with :wa
-- 3. Check main.lua: no calc_total left? Then :qa
-- ------------------------------------------------------------

local cart = require("cart")

local items = { { price = 5, qty = 2 }, { price = 3, qty = 1 } }
print(cart.cart_total(items))
print("twice:", cart.cart_total(items) * 2)
