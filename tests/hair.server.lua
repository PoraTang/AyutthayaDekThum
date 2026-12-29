-- ทรงผมใหม่  D = หน้าแต่งตัว  F B = แถวหุ่น 12 ทรง หน้า/หลัง ทีละ 3  M = ใส่จริง เดินวิ่ง เกราะ หมวก
local S, RS, Players, Lt = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local P, Dr, Wr, Lk = require(S.Profiles), require(S.Dress), require(RS.Shared.Wardrobe), require(RS.Shared.Look)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3, bad = Vector3.new, 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function shot(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)); task.wait(0.6) end
local function press(v) workspace:SetAttribute("DressTest", v) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait(); local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(5)
	local new = {}; for _, v in ipairs(Wr.hair) do if Wr.isNew[v[1]] then table.insert(new, v[1]) end end
	if PART == "D" then
		ck("66 styles", #Wr.hair == 66 and #new == 42 and #RS.Assets.Hair:GetChildren() == 30); local seen = {}; for _, v in ipairs(Wr.hair) do ck("group " .. v[1], Wr.hairGroup[v[1]] and not seen[v[1]] or false); seen[v[1]] = true end
		for _, id in ipairs({ "slick", "part", "curtain", "crew", "mahat", "juk", "klae", "knot", "lowbun", "pony", "long", "wavy", "halfbun", "braid", "messy", "curly", "spiky", "undercut", "mohawk", "bowl", "wrap", "turban", "old", "bald" }) do if not Wr.byId.hair[id] then ck("old id kept " .. id, false) end end
		task.wait(1); press("tab:hair"); task.wait(0.5); press("pick:garland"); task.wait(3); shot("ui_all"); press("group:modern"); task.wait(1.5); press("pick:partgoldpin"); task.wait(1.6); shot("ui_new"); press("scroll:900"); press("pick:taperfade"); task.wait(1.5); shot("ui_new2"); press("pick:twintails"); task.wait(1); press("color:E3719B"); task.wait(1); shot("ui_shave"); press("tab:beard"); task.wait(1.5); shot("ui_beard")
		press("tab:hair"); task.wait(0.5); press("group:all"); press("pick:hermit"); task.wait(1.4); shot("ui_hermit"); press("go"); task.wait(3); ck("saved new hair", P.get(plr).look and P.get(plr).look.hair == "hermit")
	else
		Dr.choose(plr, Wr.default); task.wait(2); char = plr.Character; local root = char.HumanoidRootPart
		local HOME = V3(-60, 5, 136); char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))); Lt.ClockTime = 10; workspace:SetAttribute("Press", "nogui")
		if PART:match("^[FB]%d$") then
			local page = tonumber(PART:sub(2)); new = table.move(new, page * 12 - 11, math.min(page * 12, #new), 1, {})
			root.Anchored = true; char:PivotTo(CFrame.new(-60, 5, 110)); local back = PART:sub(1, 1) == "B"
			local shirts = { "v", "v", "soldier", "robe", "v", "soldier", "sabai", "sabai", "wrapchest", "sabai", "wrapchest", "sabai" }; local at = {}
			for i, id in ipairs(new) do
				local look = Wr.clean({ hair = id, hairC = ({ "33211A", "8A6248", "241B17", "9A4E24", "5F6066", "9E5C68" })[i % 6 + 1], hairC2 = ({ "A8743C", "EAD7A4", "5F6066", "F0A468", "F4F1EA", "F2B8B8" })[i % 6 + 1], shirt = shirts[i], shirtC = ({ "8D8A99", "24405F", "A84A78", "3F5A40" })[i % 4 + 1], shirtC2 = "E0A43A" })
				local m = Players:CreateHumanoidModelFromDescription(Lk.desc(look), Enum.HumanoidRigType.R15); m.HumanoidRootPart.Anchored = true; m.Humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
				m.Parent = workspace; task.wait(); Lk.apply(m, look); task.wait(0.1)
				local p = V3(-60 + ((i - 1) % 4 - 1.5) * 3.7, 5, 140 + math.floor((i - 1) / 4) * 14); m:PivotTo(CFrame.lookAt(p, p + V3(0, 0, back and -1 or 1)) * CFrame.Angles(0, back and -0.4 or 0.4, 0)); at[i] = p
				local n, broken = 0, false; for _, q in ipairs(m.LookParts:GetChildren()) do if q:IsA("BasePart") and tostring(q:GetAttribute("Tone")):find("hair") or q:IsA("BasePart") and (q.Position - m.Head.Position).Magnitude < 3.2 then n = n + 1; if q.Position ~= q.Position or q.Size.Magnitude > 6 or (q.Position - m.Head.Position).Magnitude > 4.5 and tostring(q:GetAttribute("Tone")):find("hair") then broken = true end end end
				ck("built " .. id, not broken and n > 0, n)
			end
			for i = 1, #new, 4 do local p = at[i]; workspace:SetAttribute("Cam", ("%g,%g,%g,%g,%g,%g"):format(-60, 7.4, p.Z + 5.6, -60, 6.5, p.Z)); task.wait(0.9); shot("h" .. i) end
		else
			local A = require(RS.Shared.Armors); local suit; for k, v in pairs(A) do if type(v) == "table" and not v.helmet and v.make then suit = k end end
			for _, t in ipairs({ { "longstraight", {} }, { "twintails", {} }, { "warlord", {} }, { "longwavy", { "ngop" } }, { "warriorband", {} }, { "blowout", {} } }) do
				Lk.apply(char, Wr.clean({ hair = t[1], hairC = "33211A", hairC2 = "8A5A36", shirt = "soldier", acc = t[2] }), true, t[1] == "warlord" and suit or nil); workspace:SetAttribute("StTest", "stop"); char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1)))
				workspace:SetAttribute("Follow", V3(4, 1.6, -6)); task.wait(0.5); workspace:SetAttribute("TestRun", true); workspace:SetAttribute("StTest", "walk"); task.wait(1); shot("run_" .. t[1]); workspace:SetAttribute("TestRun", false)
			end
			ck("ran", true)
		end
	end
end)
if not ok then ck("test script", false, err) end
print("RESULT " .. (bad == 0 and "ok" or bad .. " failed"))
game:GetService("StudioTestService"):EndTest("done")
