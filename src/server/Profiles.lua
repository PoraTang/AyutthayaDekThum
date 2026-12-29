-- เก็บข้อมูลผู้เล่น (บันทึกจริงเมื่อเผยแพร่เกมและเปิด Studio Access to API Services)
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local Run = game:GetService("RunService")
local HttpService = game:GetService("HttpService")
local G = require(RS.Shared.GameData)
local Event = RS.Event
local P = { data = {} }
local store
pcall(function() store = game:GetService("DataStoreService"):GetDataStore("AyutthayaRPG_v1") end)

local function fresh()
	return { money = 20, xp = 0, level = 1, path = nil, items = {}, weapons = {}, up = {}, armors = {}, active = {}, done = {}, yant = { own = {}, wear = {} }, count = {}, horses = {}, home = "sita", noHorse = true } -- home: ผู้เล่นใหม่เกิดที่บ้านสีทาจนกว่าจะถึงกรุง (Raid.lua)  noHorse: เริ่มมือเปล่าและยังไม่มีม้า จนจบงานจับม้า (WildHorse.lua)
end
function P.get(plr) return P.data[plr] end
-- ยังไม่มีม้าตัวแรกไหม   ตอนกด Play ใน Studio เล่นงานจับม้าได้จนกว่าจะผ่าน แม้ข้อมูลเก่ามีม้าอยู่แล้ว   workspace.NoSita = ข้ามบทเริ่มต้น
function P.foal(d)
	if workspace:GetAttribute("NoSita") or (d.active.first_horse or 0) >= 1 then return false end
	return d.noHorse == true or Run:IsStudio() and not d.done.first_horse
end
-- เจ้าของเกม (และทุกคนตอนทดสอบใน Studio) ใช้อาวุธและชุดได้ทุกแบบ โดยไม่บันทึกว่าเป็นของที่หามาได้
P.TEST_ALL_IN_STUDIO = true
local tester = setmetatable({}, { __mode = "k" })
function P.tester(plr)
	if tester[plr] == nil then
		local yes = Run:IsStudio() and P.TEST_ALL_IN_STUDIO
		if not yes and game.CreatorType == Enum.CreatorType.User then yes = game.CreatorId == plr.UserId
		elseif not yes then local ok, r = pcall(plr.GetRankInGroup, plr, game.CreatorId); if not ok then return false end; yes = r == 255 end
		tester[plr] = yes
	end
	return tester[plr]
end
-- ระดับตีบวก: up[อาวุธ] = { lv = ระดับ, f = พลาดติดกันกี่ครั้ง }
-- ตอนกด Play ใน Studio ตีบวกฟรีได้ทุกเล่ม โดยแยกจากข้อมูลจริงและไม่บันทึก (ในเกมที่เผยแพร่แล้วไม่มีผล)
P.FREE_UPGRADE_IN_STUDIO = true
local trial = setmetatable({}, { __mode = "k" })
function P.free(plr) return Run:IsStudio() and P.FREE_UPGRADE_IN_STUDIO and P.tester(plr) end
function P.ups(plr)
	if P.free(plr) then trial[plr] = trial[plr] or {}; return trial[plr] end
	local d = P.data[plr]; return d and d.up or {}
end
function P.plus(plr, id) local u = P.ups(plr)[id]; return u and u.lv or 0 end
-- อาชีพ: ตอนทดสอบใน Studio เลือกได้อิสระ แยกจากข้อมูลจริง
local trialClass = setmetatable({}, { __mode = "k" })
function P.class(plr) if P.free(plr) and trialClass[plr] then return trialClass[plr] end; local d = P.data[plr]; return d and d.class end
function P.setClass(plr, id) if P.free(plr) then trialClass[plr] = id else P.data[plr].class = id end end
function P.stats() return { hp = 0, guard = 0, stamina = 0, power = 0 } end -- ตัวเต็มอยู่ใน Armor.lua
-- ตัวนับสะสมสำหรับเงื่อนไขยันต์ (ปราบอะไร ขุดกี่ก้อน ขายได้เท่าไร)
function P.tally(plr, key, n) local d = P.data[plr]; if d then d.count[key] = (d.count[key] or 0) + (n or 1) end end
-- ตัวคูณจากยันต์ ตัวเต็มอยู่ใน Yantra.lua
function P.healMult() return 1 end
function P.spell() return 1 end
function P.price(_, g) return g.buy end
function P.xpUp(_, n) return n end -- ยันต์โสฬสมงคล ตัวเต็มอยู่ใน Yantra.lua
function P.notify(plr, text, tone) Event:FireClient(plr, "notify", text, tone) end
function P.push(plr)
	local d = P.data[plr]
	if not d then return end
	local markers = P.markers and P.markers(plr) or {}
	Event:FireClient(plr, "state", { money = d.money, xp = d.xp, need = G.xpFor(d.level), level = d.level, path = d.path, items = d.items, weapons = d.weapons, up = P.ups(plr), class = P.class(plr), free = P.free(plr) or nil, active = d.active, markers = markers, look = d.look, armors = d.armors, armor = d.armor, stats = P.stats(plr), all = P.tester(plr) or nil, done = d.done, count = d.count, arts = P.artState and P.artState(plr) or nil, yant = P.yantState and P.yantState(plr) or nil, seal = d.seal, war = d.war, daily = P.dailyState and P.dailyState(plr) or nil, horses = P.horseState and P.horseState(plr) or nil, cut = P.price(plr, { buy = 100 }) / 100 })
	local ls = plr:FindFirstChild("leaderstats")
	if ls then ls["เลเวล"].Value = d.level; ls[G.MONEY].Value = d.money end
end
function P.addItem(plr, id, n)
	local d = P.data[plr]
	if not d then return end
	d.items[id] = math.max(0, (d.items[id] or 0) + n)
end
function P.applyLevel(plr, heal)
	local d, char = P.data[plr], plr.Character
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	if d and hum then
		local part = hum.Health / math.max(hum.MaxHealth, 1)
		hum.MaxHealth = 100 + (d.level - 1) * 12 + P.stats(plr).hp
		hum.Health = heal and hum.MaxHealth or part * hum.MaxHealth
		plr:SetAttribute("MaxStamina", G.STAMINA + P.stats(plr).stamina)
	end
end
function P.reward(plr, r)
	local d = P.data[plr]
	if not d then return end
	local msg = {}
	if r.money then d.money = d.money + r.money; table.insert(msg, "+" .. r.money .. " " .. G.MONEY) end
	if r.armor then P.giveArmor(plr, r.armor); table.insert(msg, "ได้ " .. G.armors[r.armor].name) end
	for id, n in pairs(r.item or {}) do P.addItem(plr, id, n); table.insert(msg, "+" .. n .. " " .. G.items[id].name) end
	if r.weapon then P.giveWeapon(plr, r.weapon); table.insert(msg, "ได้ " .. G.weapons[r.weapon].name) end
	if r.xp then
		local n = P.xpUp(plr, r.xp)
		d.xp = d.xp + n
		table.insert(msg, "+" .. n .. " XP")
		while d.xp >= G.xpFor(d.level) do
			d.xp = d.xp - G.xpFor(d.level)
			d.level = d.level + 1
			P.applyLevel(plr, true)
			Event:FireClient(plr, "level", d.level)
		end
	end
	if #msg > 0 then P.notify(plr, table.concat(msg, "   "), "good") end
	P.push(plr)
end

---------------- บันทึกและโหลด ----------------
-- ทุกครั้งที่เข้าเกมจะจองข้อมูลไว้ด้วยรหัสของรอบนั้น เซิร์ฟเวอร์อื่นจึงเขียนทับกันไม่ได้
local AUTOSAVE, LOCK_SECONDS = 60, 180
P.store, P.retryWait = store, 2
local sessions, leaving = {}, 0

-- คืน "ok", ข้อมูลเดิม (nil ถ้าเป็นผู้เล่นใหม่) | "locked" | "error"
function P.open(userId, session, tries)
	local result, data = "error", nil
	for i = 1, tries do
		local locked = false
		local ok, err = pcall(function()
			P.store:UpdateAsync("p_" .. userId, function(old)
				locked = false
				old = type(old) == "table" and old or {}
				local lock = old._lock
				if lock and lock.id ~= session and os.time() - lock.t < LOCK_SECONDS then locked = true; return nil end
				old._lock = { id = session, t = os.time() }
				data = old
				return old
			end)
		end)
		if ok and not locked then
			data = table.clone(data); data._lock = nil
			return "ok", next(data) and data or nil
		end
		result = ok and "locked" or "error"
		if not ok then warn("โหลดข้อมูลผู้เล่นไม่สำเร็จ ครั้งที่ " .. i .. ": " .. tostring(err)) end
		if i < tries then task.wait(P.retryWait * (locked and 2 or i)) end
	end
	return result
end
-- คืน "ok" | "lost" (รอบอื่นจองไปแล้ว ห้ามเขียนทับ) | "error"
function P.write(userId, session, d, release, tries)
	local copy = table.clone(d)
	copy._lock = not release and { id = session, t = os.time() } or nil
	for i = 1, tries do
		local lost = false
		local ok, err = pcall(function()
			P.store:UpdateAsync("p_" .. userId, function(old)
				local lock = type(old) == "table" and old._lock
				lost = not (lock and lock.id == session)
				if lost then return nil end
				if copy._lock then copy._lock.t = os.time() end
				return copy
			end)
		end)
		if ok then return lost and "lost" or "ok" end
		warn("บันทึกข้อมูลไม่สำเร็จ ครั้งที่ " .. i .. ": " .. tostring(err))
		if i < tries then task.wait(P.retryWait * i) end
	end
	return "error"
end

function P.join(plr)
	if P.data[plr] or sessions[plr] then return end
	local session = HttpService:GenerateGUID(false)
	sessions[plr] = session
	local d, saves = fresh(), false
	if P.store then
		local studio = Run:IsStudio()
		local result, saved = P.open(plr.UserId, session, studio and 1 or 8)
		if result == "ok" then
			for k, v in pairs(saved or {}) do d[k] = v end
			if saved and next(saved) then d.home, d.noHorse = saved.home, saved.noHorse end -- คนเก่าเกิดที่เมืองเหมือนเดิม
			saves = true
		elseif not studio then
			-- ไม่ปล่อยให้เล่นต่อด้วยข้อมูลเปล่า เพราะทุกอย่างที่ทำจะหายหมด
			sessions[plr] = nil
			plr:Kick(result == "locked" and "ข้อมูลของคุณยังบันทึกจากเซิร์ฟเวอร์เดิมไม่เสร็จ กรุณาเข้าใหม่ในอีก 3 นาที" or "โหลดข้อมูลที่บันทึกไว้ไม่สำเร็จ กรุณาเข้าเกมใหม่อีกครั้ง ข้อมูลเดิมยังอยู่ครบ")
			return
		end
	end
	if not plr.Parent then -- ออกไประหว่างโหลด: คืนการจอง
		sessions[plr] = nil
		if saves then P.write(plr.UserId, session, d, true, 3) end
		return
	end
	if not saves then sessions[plr] = false end
	P.data[plr] = d
	local ls = Instance.new("Folder"); ls.Name = "leaderstats"
	for _, n in ipairs({ "เลเวล", G.MONEY }) do local v = Instance.new("IntValue"); v.Name = n; v.Parent = ls end
	ls.Parent = plr
	if not saves then task.delay(3, P.notify, plr, "โหมดทดสอบ: รอบนี้จะไม่บันทึกความคืบหน้า", "bad") end
end
function P.leave(plr)
	local d, session = P.data[plr], sessions[plr]
	if not d then return end -- ยังโหลดไม่เสร็จ หรือบันทึกไปแล้ว
	P.data[plr], sessions[plr] = nil, nil
	if not session then return end
	leaving = leaving + 1
	P.write(plr.UserId, session, d, true, 5)
	leaving = leaving - 1
end
task.spawn(function()
	while true do
		task.wait(AUTOSAVE)
		for _, plr in ipairs(Players:GetPlayers()) do
			local d, session = P.data[plr], sessions[plr]
			if d and session then
				task.spawn(function()
					if P.write(plr.UserId, session, d, false, 2) == "lost" and P.data[plr] == d then
						P.data[plr], sessions[plr] = nil, nil
						plr:Kick("บัญชีนี้เข้าเล่นจากเซิร์ฟเวอร์อื่นแล้ว")
					end
				end)
			end
		end
	end
end)
game:BindToClose(function()
	for _, plr in ipairs(Players:GetPlayers()) do task.spawn(P.leave, plr) end
	local t = os.clock()
	repeat task.wait(0.1) until leaving == 0 or os.clock() - t > 25
end)
return P
