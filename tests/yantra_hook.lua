
-- เฉพาะไฟล์ทดสอบ: กดปุ่มยันต์และหน้ายันต์แทนผู้เล่น  YtTest = "use:1" "open" "sel:d5" "act" "close" "info:3"
workspace:GetAttributeChangedSignal("YtTest"):Connect(function()
	local c, v = (workspace:GetAttribute("YtTest") or ""):match("(%a+):?(.*)")
	local function ck(n, ok, x) print((ok and "PASS " or "FAIL ") .. "yt " .. n .. "  " .. tostring(x or "")) end
	local function fits(name) local cut = {}; for _, l in ipairs(wg:GetDescendants()) do if (l:IsA("TextLabel") or l:IsA("TextButton")) and l.Visible and l.Text ~= "" and not l.TextFits then local p, up = l, true; while p and p ~= wg do if p:IsA("GuiObject") and not p.Visible then up = false end; p = p.Parent end; if up then table.insert(cut, l.Text) end end end; ck("text fits " .. name, #cut == 0, table.concat(cut, " | ")) end
	if c == "use" then use(tonumber(v))
	elseif c == "open" then me:SetAttribute("OpenYant", os.clock()); task.wait(0.4); ck("window opens", wg.Enabled and not bar.Visible); fits("window " .. tab)
	elseif c == "empty" then use(2); task.wait(0.4); ck("empty slot opens window", wg.Enabled); close(); task.wait(0.3)
	elseif c == "sel" then tab = L.list[v].path; sel = v; draw(); task.wait(0.2); fits(v)
	elseif c == "fitall" then for _, p in ipairs({ "white", "dark" }) do for _, id in ipairs(L.order[p]) do tab, sel = p, id; draw(); Run.Heartbeat:Wait(); fits(id) end end
	elseif c == "act" then if state.yant.own[sel] then Request:FireServer("yantWear", sel) else Request:FireServer("yantTake", sel) end
	elseif c == "clean" then task.spawn(function() local n, worst, t0 = 0, 0, os.clock(); while os.clock() - t0 < 2.6 do local dt = Run.Heartbeat:Wait(); n = n + 1; if os.clock() - t0 > 0.45 then worst = math.max(worst, dt) end end; print(string.format("RESULT fps %s  avg %.0f  worst %.0f ms", v, n / 2.6, worst * 1000)) end)
		for _, p in ipairs(workspace.CombatFx:GetDescendants()) do if p:IsA("BasePart") then p.LocalTransparencyModifier = 1; p.Size = V3(0.05, 0.05, 0.05); for _, q in ipairs(p:GetChildren()) do q:Destroy() end end end; for _, h in ipairs(gui:GetChildren()) do if h:IsA("Highlight") or h:IsA("BillboardGui") then h:Destroy() end end
		local cam, r = workspace.CurrentCamera, rootOf(me.Character); cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = CFrame.lookAt(r.Position + V3(5, 9, -19), r.Position + V3(0, 3, 12)); cam.FieldOfView = 70
	elseif c == "cam" then local n = {}; for x in v:gmatch("[%-%d%.]+") do table.insert(n, tonumber(x)) end; local cam, r = workspace.CurrentCamera, V3(-60, 5, 136); cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = CFrame.lookAt(r + V3(n[1], n[2], n[3]), r + V3(n[4], n[5], n[6])); cam.FieldOfView = 55
	elseif c == "face" then -- ตั้งโมเดลนิ่งให้กล้องถ่ายหน้า
		local R0 = V3(-60, 5, 136); local at = function(x, y, z, a) return CF(R0 + V3(x, y - 3, z)) * ANG(0, pi + (a or 0), 0) end; for _, x in ipairs(Fx.folder:GetChildren()) do x:Destroy() end; local O = { life = 6 }
		if v == "1" then Mo.tiger(1.1, O).at(at(-5, 0, -6, 0.5), Mo.gallop(0.8, 0.3)); Mo.buffalo(0.95, O).at(at(6, 0, -8, -0.45), Mo.gallop(1, 0.25))
		elseif v == "2" then local o = Mo.rig({ { "naga_head", CF(), 1.1 } }, O); o.at(at(-6, 5.5, -5, 0.5)); Mo.croc(0.8, O).at(at(5, 1.9, -7, -0.6), function(j) return j == "up" and ANG(0.42, 0, 0) or j == "low" and ANG(-0.2, 0, 0) or j == "tail" and ANG(0, 0.4, 0) or CF() end)
		else Mo.bird("crow", 2.4, O).at(at(-5.5, 6, 0, 0.6), Mo.flap(0.5)); Mo.bird("sali", 2.4, O).at(at(0, 5, 1, -0.5), Mo.flap(0.4)); Mo.rig({ { "prai", CF(), 1.5 } }, O).at(at(5.5, 6, 0, -0.45)); Mo.rig({ { "cent_head", CF(), 1.5 } }, O).at(at(0, 1.4, 3, 0.25)) end
	elseif c == "lab" then
		local A = game:GetService("AssetService"); local function mk(n) local e = A:CreateEditableMesh(); if not e then return end; for i = 0, n - 1 do local a = i / n * 6.283; local p = { e:AddVertex(V3(math.cos(a) * 2, 0, math.sin(a) * 2)), e:AddVertex(V3(math.cos(a + 0.01) * 2, 0, math.sin(a + 0.01) * 2)), e:AddVertex(V3(0, 4, 0)) }; local col = e:AddColor(Color3.new(1, i / n, 0), 1); e:SetFaceColors(e:AddTriangle(p[1], p[3], p[2]), { col, col, col }) end; return e end
		local L = {}; for i = 1, 60 do local e = A:CreateEditableMesh(); if not e then break end; L[i] = e end; print("RESULT lab empty meshes", #L); for _, e in ipairs(L) do e:Destroy() end; task.wait(0.3)
		local I = {}; for i = 1, 90 do local e = A:CreateEditableImage({ Size = Vector2.new(512, 512) }); if not e then break end; I[i] = e end; print("RESULT lab images 512", #I); for _, e in ipairs(I) do e:Destroy() end; task.wait(0.3)
		local n = 0; local ok, er = pcall(function() for i = 1, 40 do local e = mk(1500); if not e then break end; local c = A:CreateDataModelContentAsync(Content.fromObject(e)); e:Destroy(); local p = A:CreateMeshPartAsync(c, { CollisionFidelity = Enum.CollisionFidelity.Box }); p.Anchored = true; p.CFrame = CFrame.new(-60 + (i % 10 - 5) * 4, 4 + i // 10 * 5, 150); p.Parent = workspace; n = i end end); print("RESULT lab static copies", n, ok, tostring(er))
		local m, F = 0, {}; local ok2, er2 = pcall(function() for i = 1, 40 do local e = mk(1500); if not e then break end; local c = A:CreateEditableMeshAsync(Content.fromObject(e), { FixedSize = true }); e:Destroy(); if not c then break end; F[i] = c; m = i end end); print("RESULT lab fixed copies", m, ok2, tostring(er2))
	elseif c == "models" then local t0 = os.clock(); local w, nf = 0, 0; local k = Run.Heartbeat:Connect(function(dt) w = math.max(w, dt); nf = nf + 1 end); Mo.all(); k:Disconnect(); ck("models built", not Mo.failed, "static " .. Mo.kinds.static .. " fixed " .. Mo.kinds.fixed .. " " .. tostring(Mo.why) .. string.format(" %.1f s  worst frame %.0f ms  avg %.0f fps", os.clock() - t0, w * 1000, nf / (os.clock() - t0)))
	elseif c == "dlg" then local ok = false; for _, l in ipairs(me.PlayerGui:GetDescendants()) do if l:IsA("TextButton") and l.Text == "ลงยันต์" then local p, up = l, true; while p and not p:IsA("LayerCollector") do if p:IsA("GuiObject") and not p.Visible then up = false end; p = p.Parent end; ok = ok or up end end; ck("teacher offers yantra", ok)
	elseif c == "close" then close(); task.wait(0.3); ck("window closes", not wg.Enabled)
	elseif c == "info" then
		local n, m = 0, 0; for _, x in ipairs(btn) do if x.id then n = n + 1 end; if x.art then m = m + 1 end end
		ck("buttons " .. v, n == tonumber(v) and m == n and bar.Visible, n); ck("art drawn", not Y.failed and (n == 0 or next(made) ~= nil))
		local s = me.PlayerGui.Skills.Root:FindFirstChildOfClass("Frame"); print("INFO rror bar " .. tostring(bar.AbsolutePosition) .. tostring(bar.AbsoluteSize) .. " skills " .. tostring(s.AbsolutePosition) .. tostring(s.AbsoluteSize) .. " screen " .. tostring(gui.AbsoluteSize))
	end
end)
