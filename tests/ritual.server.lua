-- ตรวจพิธีลงยันต์  R = กติกาและพลังตามความขลัง  K H S T = เล่นจริงสำนักพระอาจารย์คง ฤๅษี หมอผีดำ พ่อครูเสือ  Z = ไม่ทำอะไรเลย ลงซ้ำ และเลิกกลางคัน
local S, RS, Players = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players")
local P, F, E, Y, Rt = require(S.Profiles), require(S.Fight), require(S.Enemies), require(S.Yantra), require(S.Ritual)
local L = require(RS.Shared.Yantra)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3 = Vector3.new
local bad = 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(5)
	local W = require(RS.Shared.Wardrobe); local lk = table.clone(W.default); if PART == "S" then lk.hair = "long" end; require(S.Dress).choose(plr, lk); task.wait(2)
	char = plr.Character; local root, hum = char.HumanoidRootPart, char.Humanoid; local d = P.get(plr)
	local got; local fire = RS.Request.OnServerEvent:Connect(function(_, k, s) if k == "ritualDone" then got = s end end)
	local function visit(p) pcall(plr.RequestStreamAroundAsync, plr, p, 5); char:PivotTo(CFrame.new(p)); task.wait(0.6) end
	local function rt(v) workspace:SetAttribute("RtTest", v) end
	if PART == "R" then
		P.FREE_UPGRADE_IN_STUDIO = false; d.path, d.level, d.money, d.merit = "white", 20, 5000, 500; d.done.learn_white = true
		ck("grades", L.grade(0) == 0.8 and L.grade(59) == 0.8 and L.grade(60) == 1 and L.grade(89) == 1 and L.grade(90) == 1.1 and L.grade(true) == 1)
		ck("far from teacher refused", not Rt.start(plr, "w1")); visit(V3(280, 6, 66)); hum.Sit = false; ck("wrong path refused", not Rt.start(plr, "d1")); ck("bad id refused", not Rt.start(plr, 5) and not Rt.start(plr, "x"))
		d.items = { herb = 15 }; d.count.tonic = 3; Rt.MIN = 0.5
		ck("starts", Rt.start(plr, "w3") and root.Anchored); ck("nothing taken at start", d.items.herb == 15 and d.money == 5000 and not d.yant.own.w3); ck("no second start", not Rt.start(plr, "w1"))
		hum.MaxHealth, hum.Health = 1000, 1000; E.hurtPlayer(plr, hum, 200, nil, true); ck("safe during ritual", hum.Health == 1000, hum.Health)
		ck("too fast refused", not Rt.finish(plr, 100)); Rt.stop(plr); ck("quit keeps offerings", d.items.herb == 15 and d.money == 5000 and not root.Anchored)
		Rt.start(plr, "w3"); task.wait(0.6); for _, v in ipairs({ "x", 0 / 0, {} }) do ck("bad score refused", not Rt.finish(plr, v)) end; Rt.finish(plr, 1e9)
		ck("finished, clamped, paid once", d.yant.own.w3 == 100 and d.items.herb == 0 and d.money == 4920, tostring(d.yant.own.w3) .. " " .. d.money); ck("cannot finish twice", not Rt.finish(plr, 50)); ck("worn", Y.has(plr, "w3"))
		ck("passive 110%", math.abs(P.healMult(plr) - 1.275) < 1e-6, P.healMult(plr)); d.yant.own.w3 = 40; ck("passive 80%", math.abs(P.healMult(plr) - 1.2) < 1e-6); d.yant.own.w3 = true; ck("old save 100%", math.abs(P.healMult(plr) - 1.25) < 1e-6)
		d.yant.own.w3 = 70; ck("redo starts from result page", Rt.start(plr, "w3")); task.wait(0.6); Rt.finish(plr, 50); ck("worse redo keeps best, half fee", d.yant.own.w3 == 70 and d.money == 4880, d.money); Rt.start(plr, "w3"); task.wait(0.6); Rt.finish(plr, 95); ck("better redo kept", d.yant.own.w3 == 95 and d.money == 4840); Rt.stop(plr); ck("released", not root.Anchored)
		d.money = 0; ck("redo needs money", not Rt.start(plr, "w3")); local p = L.scaled("w8", 1.1); ck("cast scaled", math.abs(p.power - 2.86) < 1e-6 and p.r == 11 and L.list.w8.p.power == 2.6); ck("shield count", L.scaled("w1", 0.8).hits == 7 and L.scaled("w1", 1.1).hits == 10)
		task.wait(1)
	else
		local id = ({ K = "w1", H = "w6", S = "d1", T = "d6", Z = "w2", A = "w10", B = "d15" })[PART]; char:PivotTo(CFrame.new(-60, 5, 136)); task.wait(1)
		rt(PART == "Z" and "auto:0" or (PART == "T" or PART == "H") and "auto:0.62" or "auto:1"); ck("starts", Rt.start(plr, id)); local t0 = os.clock()
		task.wait(2.2); mark("wai"); task.wait(1.9); mark("needle"); task.wait(3.2); mark("line")
		if PART == "Z" then task.wait(24) end
		while os.clock() - t0 < 60 and not got do task.wait(3.2); mark("play" .. math.floor(os.clock() - t0)) end
		ck("score sent", got ~= nil, tostring(got) .. " after " .. math.floor(os.clock() - t0) .. " s"); task.wait(1.6); mark("glow"); task.wait(1.1); mark("burst"); task.wait(2.6); mark("result")
		if PART == "Z" then
			ck("idle scores low", got and got < 15, got); got = nil; rt("auto:1"); rt("again"); task.wait(7); mark("again"); ck("redo runs", plr:GetAttribute("Ritual") == id and root.Anchored); rt("quit"); task.wait(1.5); ck("quit frees player", not root.Anchored and plr:GetAttribute("Ritual") == nil); mark("back")
		else ck("score kept", L.score(P.yantState(plr).own[id]) == got); task.wait(0.8); rt("use"); task.wait(1.6); ck("closed", not root.Anchored); mark("back")
			if got >= 90 then Y.wear(plr, id); task.wait(0.3); Y.cast(plr, L.list[id].big and "8" or "5", root.Position + V3(0, 0, -10)); workspace:SetAttribute("Follow", V3(0, 4, 9)); task.wait(0.9); mark("shine") end end
	end
	fire:Disconnect()
end)
if not ok then ck("script", false, err) end
task.wait(1); print("RESULT " .. (bad == 0 and "ok" or bad .. " failed"))
game:GetService("StudioTestService"):EndTest("done")
