-- ดวลกันระหว่างผู้เล่น: ท้า → อีกฝ่ายกดรับ → นับ 3 → สู้ในวง   ไม่มีใครตายจริง ไม่เสียของ
-- ใช้ระบบตีเดิมทั้งหมด: ระหว่างดวล ตัวคู่แข่งถูกใส่ใน E.list ให้คู่ของเขาตีได้คนเดียว (e.duel, e.only)
local RS, Players = game:GetService("ReplicatedStorage"), game:GetService("Players")
local E, P, F, T, M = require(script.Parent.Enemies), require(script.Parent.Profiles), require(script.Parent.Fight), require(script.Parent.Party), require(script.Parent.Mounts)
local C = require(script.Parent.Cannons)
require(script.Parent.WarGate); require(script.Parent.Trials) -- ให้จุดต่อของดวลอยู่ชั้นนอกสุด
local G, A = require(RS.Shared.GameData), require(RS.Shared.Moves)
local V3 = Vector3.new
local D = { on = {}, ASK = 20, NEAR = 90, R = 36, READY = 3, LONG = 120, OUT = 4 } -- ASK = คำท้าอยู่กี่วินาที, NEAR = ต้องอยู่ใกล้กันแค่ไหน, R = รัศมีวง, OUT = ออกนอกวงได้กี่วินาที
D.SHARE = 0.055 -- ฟันหนึ่งครั้ง (จังหวะครึ่งวินาที) = เลือดกี่ส่วนของคู่ต่อสู้ อาวุธและเลเวลไม่ทำให้ได้เปรียบ วัดกันที่ฝีมือ
local asked = {}
local folder = Instance.new("Folder"); folder.Name = "Duels"; folder.Parent = workspace
local function flat(v) return V3(v.X, 0, v.Z) end
local function live(p) local c = p.Character; local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid"); if r and h and h.Health > 0 then return r, h, c end end
local function busy(p) for _, k in ipairs({ "WarGate", "Trial", "Ritual", "Dressing", "Intro", "Down" }) do if p:GetAttribute(k) then return true end end; local _, h, c = live(p); return not h or h.SeatPart ~= nil or C.users[p] ~= nil end
local function note(p, t, tone) T.send(p, "notify", t, tone) end
local function say(p, top, main, sub, tone) T.send(p, "war", "say", top, main, sub, tone) end

---------------- ความเสียหายในดวล ----------------
-- อาวุธช้าตีแรงกว่า อาวุธเร็วตีเบากว่า คิดจากจังหวะจริงของอาวุธ
local function beat(w)
	local s, sum = A.of(w).steps, 0; for _, x in ipairs(s) do sum = sum + x.next end; local t = sum / #s / (w.speed or 1)
	if w.bow and not w.bow.cross then return w.bow.draw + 0.35 end
	if w.gun then t = t + (w.gun.reload or 0) / math.max(1, w.gun.shots or 1) end
	return t
end
D.beat = beat
local damage = E.damage
function E.damage(plr, e, n, opt)
	if not e.duel then return damage(plr, e, n, opt) end
	local s = e.duel; if e.only ~= plr or s.over or not s.go then return end
	opt = opt or {}; local w, id; if plr.Character then w, id = F.held(plr.Character) end; w = w or G.fist
	local base = math.max(1, F.power(plr, w, id)); n = E.boost(plr, e, n, opt)
	local cut = e.hum.MaxHealth * D.SHARE * math.clamp(n / base, 0.05, 4) * math.clamp(beat(w) / 0.5, 0.55, 3.4)
	local h0 = e.hum.Health; e.hitAt = os.clock()
	E.hurtPlayer(e.owner, e.hum, math.max(1, cut), s.body[plr], w.gun ~= nil and not opt.dot)
	local lost = math.floor(h0 - e.hum.Health + 0.5); if s.over then lost = math.floor(h0) end
	if lost > 0 then
		T.send(plr, "hit", e.root.Position + V3(0, 3, 0), lost, e.model, opt.crit, opt.heavy)
		if opt.push and opt.heavy and not s.over then T.send(e.owner, "yank", opt.push * 24 + V3(0, 9, 0)) end
	end
end
local stagger = E.stagger
function E.stagger(e, t) if e.duel then if e.duel.go and not e.duel.over then F.hold(e.owner, math.min(t, 0.7)) end; return end; return stagger(e, t) end
local hurt = E.hurtPlayer
function E.hurtPlayer(plr, hum, n, e, far) if D.on[plr] and not (e and e.duel) then return end; return hurt(plr, hum, n, e, far) end -- ศัตรูอื่นยุ่งไม่ได้
local veil = E.veil
function E.veil(plr) if D.on[plr] then return math.huge end; return veil(plr) end
local last, finish = F.last, nil
function F.last(plr, hum) local s = D.on[plr]; if s then finish(s, s.a == plr and s.b or s.a, "ล้มคู่ต่อสู้ได้"); return true end; return last(plr, hum) end

---------------- วง ----------------
local function ring(at)
	local m = Instance.new("Model"); m.Name = "Ring"
	for i = 1, 40 do
		local a = i / 40 * 2 * math.pi; local x, z = at.X + math.cos(a) * D.R, at.Z + math.sin(a) * D.R; local y = E.groundAt(x, z, at.Y + 14); if math.abs(y - at.Y) > 14 then y = at.Y - 3 end
		local p = Instance.new("Part"); p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, false, false
		p.Size, p.CFrame, p.Color, p.Material = V3(0.5, 0.35, D.R * 2 * math.pi / 40 * 0.8), CFrame.new(x, y + 0.3, z) * CFrame.Angles(0, -a, 0), i % 2 == 0 and Color3.fromRGB(255, 196, 70) or Color3.fromRGB(226, 60, 44), Enum.Material.Neon; p.Parent = m
	end
	m.Parent = folder; return m
end
local function proxy(s, who, foe)
	local r, h, c = live(who)
	local e = { duel = s, only = foe, owner = who, kind = "duel", data = { drops = {}, damage = 0, speed = 16 }, model = c, hum = h, root = r, home = r.Position, nextHit = 0, nextWander = 0, tracks = {}, hurt = {}, stand = 3, busy = 0, poise = 0, size = 1, reach = 0 }
	E.list[c] = e; s.body[who] = e; return e
end
function finish(s, won, why)
	if s.over then return end
	s.over = true; local lose = won and (won == s.a and s.b or s.a)
	for _, e in pairs(s.body) do E.list[e.model] = nil end
	for _, p in ipairs({ s.a, s.b }) do
		D.on[p] = nil
		if p.Parent then
			for _, k in ipairs({ "Duel", "DuelGo", "DuelAt" }) do p:SetAttribute(k, nil) end; F.guardTime(p, 3.5); local other = T.name(p == s.a and s.b or s.a)
			if not won then say(p, "หมดเวลา", "เสมอกัน", "ดวลกับ " .. other, "gold") elseif p == won then P.tally(p, "duelwin"); say(p, "ชนะดวล", other, why, "good") else P.tally(p, "duellose"); say(p, "แพ้ดวล", other .. " ชนะ", "ไม่เสียอะไร ท้าใหม่ได้เสมอ", "bad") end
			local _, h = live(p); if h then if p == lose then h.Health = 1 end; task.delay(1.4, function() if h.Parent and h.Health > 0 and D.on[p] == nil then h.Health = h.MaxHealth end end) end
		end
	end
	if won then for _, p in ipairs(Players:GetPlayers()) do if p ~= s.a and p ~= s.b then local r = live(p); if r and (r.Position - s.at).Magnitude < 220 then note(p, T.name(won) .. " ชนะดวล " .. T.name(lose), "good") end end end end
	task.delay(1.5, function() s.ring:Destroy() end)
end
local function part(p) local _, h = live(p); return h and h.Health / h.MaxHealth or 0 end
local function begin(a, b)
	local ra, rb = live(a), live(b); local s = { a = a, b = b, body = {}, at = (ra.Position + rb.Position) / 2, out = {} }; D.on[a], D.on[b] = s, s; asked[a], asked[b] = nil, nil
	for _, p in ipairs({ a, b }) do
		if M.riding[p] then M.dismount(p) end; local _, h = live(p); h.Health = h.MaxHealth
		p:SetAttribute("Duel", T.uid(p == a and b or a)); p:SetAttribute("DuelAt", s.at); p:SetAttribute("DuelGo", workspace:GetServerTimeNow() + D.READY)
	end
	s.ring = ring(s.at); proxy(s, a, b); proxy(s, b, a)
	task.spawn(function()
		local t0 = os.clock()
		while not s.over do
			task.wait(0.1); local t = os.clock() - t0; if not s.go and t >= D.READY then s.go = true end
			for _, p in ipairs({ a, b }) do
				local foe = p == a and b or a; local r = p.Parent and live(p)
				if s.over then break
				elseif not r then finish(s, foe, T.name(p) .. " ออกจากการดวล")
				elseif busy(p) or M.riding[p] then finish(s, foe, T.name(p) .. " ออกจากการดวล")
				elseif flat(r.Position - s.at).Magnitude > D.R or math.abs(r.Position.Y - s.at.Y) > 40 then s.out[p] = (s.out[p] or 0) + 0.1; if s.out[p] > D.OUT or flat(r.Position - s.at).Magnitude > D.R * 3 then finish(s, foe, T.name(p) .. " ออกนอกวง") end
				else s.out[p] = 0 end
			end
			if not s.over and t > D.READY + D.LONG then local x, y = part(a), part(b); finish(s, math.abs(x - y) > 0.02 and (x > y and a or b) or nil, "เลือดเหลือมากกว่า") end
		end
	end)
	return s
end

---------------- ท้าและตอบ ----------------
function D.ask(plr, uid)
	local who = type(uid) == "number" and T.find(uid); if not who or who == plr or not P.get(who) then return end
	if D.on[plr] or busy(plr) then return end
	if D.on[who] or busy(who) then note(plr, T.name(who) .. " ยังไม่ว่างดวล", "bad"); return end
	local a, b = live(plr), live(who); if (a.Position - b.Position).Magnitude > D.NEAR then note(plr, "ต้องไปยืนใกล้ " .. T.name(who) .. " ก่อนจึงท้าดวลได้", "bad"); return end
	local t, now = asked[who] or {}, os.clock(); asked[who] = t; local id = T.uid(plr)
	if t[id] and now < t[id] then note(plr, "ท้า " .. T.name(who) .. " ไปแล้ว รอคำตอบอยู่", "bad"); return end
	t[id] = now + D.ASK; note(plr, "ท้าดวล " .. T.name(who) .. " แล้ว รอคำตอบ", "good"); T.send(who, "duelAsk", id, T.name(plr), D.ASK); return true
end
function D.answer(plr, uid, yes)
	local t = asked[plr]; if type(uid) ~= "number" or not (t and t[uid] and os.clock() < t[uid]) then if yes == true then note(plr, "คำท้าหมดเวลาแล้ว", "bad") end; return end
	t[uid] = nil; local from = T.find(uid); if not from then return end
	if yes ~= true then note(from, T.name(plr) .. " ยังไม่รับคำท้า", "bad"); return end
	if D.on[plr] or D.on[from] or busy(plr) or busy(from) then note(plr, "ตอนนี้ยังดวลไม่ได้", "bad"); return end
	if (live(plr).Position - live(from).Position).Magnitude > D.NEAR * 1.4 then note(plr, "อยู่ไกลกันเกินไป", "bad"); return end
	return begin(from, plr)
end
Players.PlayerRemoving:Connect(function(p) asked[p] = nil; local s = D.on[p]; if s then finish(s, s.a == p and s.b or s.a, T.name(p) .. " ออกจากเกม") end end)
return D
