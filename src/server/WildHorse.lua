-- ม้าที่โจรทิ้งไว้ (เควส first_horse): เซิร์ฟเวอร์จำว่าม้าอยู่จุดไหนและไว้ใจแค่ไหน ส่วนตัวม้าที่เห็นวาดในเครื่องของเจ้าของงาน (Stray.client.lua)
-- วิ่งหรือขี่สัตว์เข้าใส่ ม้าจะเตลิดไปจุดข้างเคียง   ป้อนหญ้าครบแล้วเป็นม้าบ้านของผู้เล่นตลอดไป
local RS, Players = game:GetService("ReplicatedStorage"), game:GetService("Players")
local G, Map = require(RS.Shared.GameData), require(RS.Shared.MapData)
local P, Q, M = require(script.Parent.Profiles), require(script.Parent.Quests), require(script.Parent.Mounts)
local W, ID = {}, "first_horse"
W.FEED, W.SCARES = 3, 4 -- ป้อนกี่ครั้ง, เตลิดกี่ครั้งแล้วเหนื่อยจนไม่หนีอีก
local GATE, SPOTS, rng = Vector3.new(Map.sita.out[1], 0, Map.sita.out[2]), Map.stray, Random.new()
local run = {}
local function at(i) return Vector3.new(SPOTS[i][1], 0, SPOTS[i][2]) end
local function far(a, b) return Vector2.new(a.X - b.X, a.Z - b.Z).Magnitude end
local function root(plr) local c = plr.Character; local h, r = c and c:FindFirstChildOfClass("Humanoid"), c and c:FindFirstChild("HumanoidRootPart"); if h and r and h.Health > 0 then return r end end
local function working(plr) local d = P.get(plr); return d ~= nil and type(d.active[ID]) == "number" and d.active[ID] < G.questById[ID].count end
local function clear(plr) run[plr] = nil; for _, k in ipairs({ "HorseSpot", "HorseTrust", "HorseCalm" }) do plr:SetAttribute(k, nil) end end
local function go(plr, s, i) s.i = i; plr:SetAttribute("HorseSpot", at(i)) end
local function begin(plr)
	local list = {}; for i in ipairs(SPOTS) do local d = far(at(i), GATE); if d > 110 and d < 190 then table.insert(list, i) end end
	local s = { trust = 0, scares = 0, wait = 0 }; run[plr] = s; plr:SetAttribute("HorseTrust", 0); go(plr, s, #list > 0 and list[rng:NextInteger(1, #list)] or 1)
end
local function scare(plr, s, r)
	if s.scares >= W.SCARES then return end
	s.scares = s.scares + 1; s.wait = os.clock() + 1.5
	-- ไปทางที่ห่างจากคนไล่ที่สุด
	local best, bd; for _, i in ipairs(SPOTS[s.i][3]) do local d = far(at(i), r.Position) + rng:NextNumber(0, 25); if not bd or d > bd then best, bd = i, d end end
	if best then go(plr, s, best) end
	if s.scares >= W.SCARES then plr:SetAttribute("HorseCalm", true); P.notify(plr, "ม้าเหนื่อยแล้ว ไม่หนีอีก เดินเข้าไปหาได้เลย", "good")
	else P.notify(plr, "ม้าตกใจวิ่งหนี! เดินเข้าไปช้า ๆ อย่าวิ่ง", "bad") end
end
local function feed(plr, s)
	s.wait = os.clock() + 0.8; s.trust = s.trust + 1; plr:SetAttribute("HorseTrust", s.trust)
	if s.trust < W.FEED then return end
	P.get(plr).noHorse = nil; clear(plr); Q.progress(plr, "tame", "horse"); M.mount(plr, "Horse")
	P.notify(plr, "ม้าเป็นของคุณแล้ว! ขี่กลับไปหาลุงเส็ง ต่อไปกดปุ่มม้าเพื่อเรียกได้ทุกที่", "good"); P.push(plr)
end
function W.ask(plr, what)
	local s, r = run[plr], root(plr); if not (s and r) or not working(plr) or os.clock() < s.wait then return end
	local d = far(r.Position, at(s.i))
	if what == "scare" and d < 60 then scare(plr, s, r) elseif what == "feed" and d < 20 and not M.riding[plr] then feed(plr, s) end
end
function W.start()
	Players.PlayerRemoving:Connect(function(plr) run[plr] = nil end)
	task.spawn(function() while true do task.wait(0.5); for _, plr in ipairs(Players:GetPlayers()) do local on = working(plr); if on and not run[plr] then begin(plr) elseif not on and run[plr] then clear(plr) end end end end)
end
return W
