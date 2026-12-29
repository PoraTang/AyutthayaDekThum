-- หน้าตาผู้เล่น  S = แท็บหน้าตาในหน้าแต่งตัว  F = 16 หน้าบนตัวจริง  M = สีหน้าตอนสู้ และหน้าของตัวผู้เล่นจริง
local S, RS, Players, Lt = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local P, Dr, Wr, Lk = require(S.Profiles), require(S.Dress), require(RS.Shared.Wardrobe), require(RS.Shared.Look)
local Fc = require(RS.Shared.Faces)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3, bad = Vector3.new, 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function shot(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)); task.wait(0.6) end
local function press(v) workspace:SetAttribute("DressTest", v); task.wait(0.25) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait(); local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(5)
	if PART == "S" then
		ck("faces", #Wr.face == 17); local old = Wr.clean({ hair = "slick" }); ck("old save keeps old face", old.eye == "classic" and old.mouth == "smile"); ck("bad data", Wr.clean({ eye = "x", brow = 3, eyeC = "zz" }).eye == "classic")
		for i = 1, 40 do local r = Wr.random(Random.new(i)); if r.eye == "classic" or not Wr.byId.mouth[r.mouth] then ck("random " .. i, false) end end
		press("tab:face"); task.wait(4); shot("classic"); press("face:keen"); task.wait(3); shot("face"); press("face:sweet"); press("scroll:900"); task.wait(3); shot("face2")
		press("sub:eye"); task.wait(3.5); shot("eye"); press("sub:brow"); task.wait(2.5); shot("brow"); press("sub:mouth"); task.wait(2.5); shot("mouth"); press("sub:mark"); press("part:yant"); press("color:2F86D0"); task.wait(2.5); shot("mark")
		press("slot:2"); press("color:C4502A"); task.wait(1); shot("browcolor"); press("tab:hair"); task.wait(3); shot("hairtab"); press("go"); task.wait(3)
		local l = P.get(plr).look; ck("saved", l and l.mark == "yant" and l.eye == "doe" and l.browC == "C4502A" and l.eyeC == "2F86D0", l and l.mark)
	elseif PART == "F" then
		Dr.choose(plr, Wr.default); task.wait(2); char = plr.Character; char.HumanoidRootPart.Anchored = true; char:PivotTo(CFrame.new(-60, 5, 110)); Lt.ClockTime = 10; workspace:SetAttribute("Press", "nogui")
		local skins = { "DDA873", "DDA873", "F2CFA4", "C98F5C", "DDA873", "F2CFA4", "C98F5C", "A56B42", "F2CFA4", "FFDDBE", "FFDDBE", "DDA873", "FFDDBE", "F2CFA4", "DDA873", "FFDDBE" }
		local hairs = { "slick", "part", "curtain", "crew", "messy", "slick", "crew", "mahat", "pony", "long", "long", "wavy", "bowl", "braid", "pony", "part" }
		for i = 1, 16 do
			local look = Wr.clean({ hair = hairs[i], skin = skins[i], shirt = i > 8 and "sabai" or "v", shirtC = "A84A78" }); Wr.setFace(look, Wr.face[i + 1][1])
			local m = Players:CreateHumanoidModelFromDescription(Lk.desc(look), Enum.HumanoidRigType.R15); m.HumanoidRootPart.Anchored = true; m.Humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
			m.Parent = workspace; task.wait(); Lk.apply(m, look)
			local p = V3(-60 + ((i - 1) % 4 - 1.5) * 2.6, 5, 140 + math.floor((i - 1) / 4) * 14); m:PivotTo(CFrame.lookAt(p, p + V3(0, 0, -1)) * CFrame.Angles(0, 0.2, 0))
		end
		task.wait(3)
		for r = 0, 3 do local z = 140 + r * 14; workspace:SetAttribute("Cam", ("%g,%g,%g,%g,%g,%g"):format(-60, 6.8, z - 6.6, -60, 6.6, z)); task.wait(1.2); shot("row" .. r + 1) end
	else
		local look = Wr.clean({ hair = "crew", skin = "DDA873" }); Wr.setFace(look, "joy"); Dr.choose(plr, look); task.wait(2.5); char = plr.Character
		local HOME = V3(-60, 5, 136); char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))); Lt.ClockTime = 10; workspace:SetAttribute("Press", "nogui")
		local f = char.LookParts.Face; ck("six layers", f:FindFirstChild("Iris") and f:FindFirstChild("Brow") and not f:FindFirstChild("Smile") and true)
		local W, hum, root = require(S.Weapons), char.Humanoid, char.HumanoidRootPart
		local function face() local o = {}; for _, d in ipairs(f:GetChildren()) do if d:IsA("Decal") then table.insert(o, d.Name .. "=" .. tostring(d:GetAttribute("Show"))) end end; return table.concat(o, " ") end
		local function look_(n) local h = char.Head.Position; local c = h + root.CFrame.LookVector * 4.6 + V3(0.8, 0.4, 0); workspace:SetAttribute("Cam", ("%g,%g,%g,%g,%g,%g"):format(c.X, c.Y, c.Z, h.X, h.Y, h.Z)); task.wait(0.12); press("mood:" .. n); shot(n) end
		task.wait(1); look_("calm")
		hum:UnequipTools(); W.hand(plr, "iron_sword"); task.wait(0.15); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == "iron_sword" then hum:EquipTool(t) end end; task.wait(1)
		workspace:SetAttribute("CombatTest", "hit1"); task.wait(0.1); press("mood:swing"); task.wait(0.8); look_("fight"); task.wait(6); look_("after")
		Dr.choose(plr, Wr.default); task.wait(1.5); ck("old face back", char.LookParts.Face:FindFirstChild("Smile") ~= nil)
	end
end)
if not ok then ck("test script", false, err) end
print("RESULT " .. (bad == 0 and "ok" or bad .. " failed"))
game:GetService("StudioTestService"):EndTest("done")
