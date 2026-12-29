local L={
{"kind",{skin="C68E63",hair="part",hairC="241B17",hairC2="33211A",shirt="round",shirtC="F1E6CE",shirtC2="2B5F94"}},
{"sharp",{skin="B07850",hair="slick",beard="none",shirt="v",shirtC="7A1F1C",shirtC2="E0A43A"}},
{"stern",{skin="976040",hair="crew",beard="thin",shirt="soldier",shirtC="24405F",shirtC2="E0A43A"}},
{"cheer",{skin="D9A47A",hair="messy",hairC="33211A",hairC2="573524",shirt="vest",shirtC="6E7F3A",shirtC2="F0D27A"}},
{"calm",{skin="E9BE98",hair="knot",shirt="robe",shirtC="33306B",shirtC2="F1E6CE"}},
{"sly",{skin="C68E63",hair="curtain",hairC="33211A",hairC2="573524",beard="chin",shirt="vestdrape",shirtC="6B3A63",shirtC2="E0A43A",acc={"earring"}}},
{"scar",{skin="B07850",hair="undercut",beard="none",shirt="leather",shirtC="4A4A52",shirtC2="8A5A36",acc={"fang"}}},
{"fierce",{skin="7C4C32",hair="mohawk",beard="none",shirt="none",acc={"takrut"}}},
{"sleepy",{skin="D9A47A",hair="spiky",hairC="241B17",hairC2="33211A",shirt="tank",shirtC="2C7A6B",shirtC2="F0D27A"}},
{"elder",{skin="C68E63",hair="old",hairC="F4F1EA",hairC2="A7A49F",beard="goat",shirt="drape",shirtC="F1E6CE",shirtC2="E0A43A",acc={"beads"}}},
{"betel",{skin="976040",hair="mahat",hairC="241B17",hairC2="33211A",shirt="cross",shirtC="B23428",shirtC2="F1E6CE"}},
{"sweet",{skin="F6D7BC",hair="long",hairC="241B17",hairC2="33211A",shirt="sabai",shirtC="A84A78",shirtC2="F0D27A",acc={"flower"}}},
}
local cols={Color3.fromRGB(120,150,160),Color3.fromRGB(172,140,104),Color3.fromRGB(110,132,104)}
for i,v in L do local ok,e=pcall(person,i,v[2],v[1],i*14,0,0) if not ok then print("BAD",v[1],e) end wall(i*14,14,cols[i%3+1]) end
local c=workspace.CurrentCamera c.FieldOfView=13.5 game.Lighting.ClockTime=9.2
workspace.Terrain.Clouds.Enabled=false
local function look(i,dx) local h=H[i] c.CFrame=CFrame.lookAt(h+V(dx or -2.2,0.5,-9.5),h+V(0,-0.02,0)) c.Focus=CFrame.new(h) end
look(1) task.wait(5)
for i,v in L do if H[i] then look(i) task.wait(1.3) print("SHOT f_"..v[1].." "..DateTime.now().UnixTimestampMillis) task.wait(1.9) end end
