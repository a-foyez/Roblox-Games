-- Edit-mode test of the body-hugging strand cocoon (F13). Run with execute_luau (Edit). Set BUNDLE below:
-- 0 = default blocky R15, 239 = Woman (slim, rounded), 389 = Pilot Opal (Rthro, tall). Then screen_capture
-- from the front (0, 2001, -8) at (0, 2000, 0) and the side (6, 2001, -5). Delete CocoonTestRig and WebCocoon folders after.
-- strand() and cocoon() here are the copy pasted into StarterPlayerScripts.WebClient.
local BUNDLE = 0
local Players = game:GetService("Players")
local old = workspace:FindFirstChild("CocoonTestRig"); if old then old:Destroy() end
for _, f in workspace:GetChildren() do if f.Name == "WebCocoon" then f:Destroy() end end
local desc = Instance.new("HumanoidDescription")
if BUNDLE ~= 0 then
	local map = { ["Left Arm"] = "LeftArm", ["Right Arm"] = "RightArm", ["Left Leg"] = "LeftLeg", ["Right Leg"] = "RightLeg", Torso = "Torso", Head = "Head" }
	for _, it in game:GetService("AssetService"):GetBundleDetailsAsync(BUNDLE).Items do
		for k, prop in map do
			if string.find(it.Name, k .. "$") then (desc :: any)[prop] = it.Id end
		end
	end
end
local rig = Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R15)
rig.Name = "CocoonTestRig"
rig:PivotTo(CFrame.new(0, 2000, 0))
rig.HumanoidRootPart.Anchored = true
rig.Parent = workspace
for _, p in rig:GetDescendants() do if p:IsA("BasePart") then p.Color = Color3.fromRGB(200, 120, 90) end end

local Debris = game:GetService("Debris")
-- BEGIN COPY
-- Cocoon: criss-crossing rings of thin web strands wound tight round the body, welded to the root, gone after `time` s.
-- Strands, not body shells: the user rejected the shell look as "white clothing" (polish F4). Each strand point is placed by a ray
-- fired in at the body, so the rings hug the real shape (round or boxy, slim or wide, head, arms and legs) with a small gap (F11).
local function strand(folder: Instance, root: BasePart, a: Vector3, b: Vector3, w: number)
	local p = Instance.new("Part")
	p.Name = "WebStrand"
	p.Anchored, p.Massless = false, true
	p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = false, false, false, false
	p.Material = Enum.Material.SmoothPlastic
	p.Color = Color3.fromRGB(215, 218, 222) -- web white with a hint of grey, not a glow (F11)
	p.Transparency = 0.05
	p.Size = Vector3.new(w, w, (b - a).Magnitude + w)
	p.CFrame = CFrame.lookAt((a + b) / 2, b)
	local weld = Instance.new("WeldConstraint")
	weld.Part0, weld.Part1 = p, root
	weld.Parent = p
	p.Parent = folder
end

local function cocoon(body: Model, time: number)
	local root = body:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not root then
		return
	end
	-- the body's own parts (and hats/hair), not the root box, which can stick out of a slim torso
	local parts: { Instance } = {}
	local bottom, top = math.huge, -math.huge
	for _, d in body:GetDescendants() do
		if d:IsA("BasePart") and d ~= root and d.Transparency < 1 then
			table.insert(parts, d)
			if d.Parent == body then
				local y = root.CFrame:PointToObjectSpace(d.Position).Y
				local h = d.Size.Y / 2
				bottom, top = math.min(bottom, y - h), math.max(top, y + h)
			end
		end
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = parts
	local GAP, W, FAR = 0.1, 0.07, 6
	local folder = Instance.new("Folder")
	folder.Name = "WebCocoon"
	folder.Parent = workspace:FindFirstChild("WebFxLocal") or workspace
	local RINGS, SEG = 10, 24
	bottom, top = bottom + 0.25, top - 0.3
	for i = 0, RINGS - 1 do
		local y0 = bottom + (top - bottom) * i / (RINGS - 1)
		for side = -1, 1, 2 do
			local t0 = i * 0.7 + side -- vary where each ring starts so the strands don't line up
			local pts: { Vector3? } = {}
			local sum, hits = 0, 0
			for s = 0, SEG - 1 do
				local t = t0 + s / SEG * 2 * math.pi
				local y = y0 + side * 0.35 * math.cos(t) -- tilt: the two rings at each height cross at the front and back
				local dir = Vector3.new(math.cos(t), 0, math.sin(t))
				local axis = Vector3.new(0, y, 0)
				local hit = workspace:Raycast(root.CFrame * (axis + dir * FAR), root.CFrame:VectorToWorldSpace(-dir * FAR), params)
				if hit then
					local r = FAR - hit.Distance + GAP
					pts[s + 1] = axis + dir * r
					sum, hits = sum + r, hits + 1
				end
			end
			if hits < SEG / 2 then
				continue -- above the head or below the feet: nothing to wrap
			end
			-- a ray that slipped through a gap (between the legs, under an arm) takes the ring's average size
			for s = 0, SEG - 1 do
				if not pts[s + 1] then
					local t = t0 + s / SEG * 2 * math.pi
					pts[s + 1] = Vector3.new(0, y0 + side * 0.35 * math.cos(t), 0) + Vector3.new(math.cos(t), 0, math.sin(t)) * (sum / hits)
				end
			end
			-- bridge dips (torso between an arm and the chest) so rings don't zig-zag in and out: only ever moves a point outward
			for _ = 1, 3 do
				for s = 1, SEG do
					local p, a, b = pts[s] :: Vector3, pts[(s - 2) % SEG + 1] :: Vector3, pts[s % SEG + 1] :: Vector3
					local flat, need = Vector3.new(p.X, 0, p.Z), ((Vector3.new(a.X, 0, a.Z)).Magnitude + (Vector3.new(b.X, 0, b.Z)).Magnitude) / 2
					if flat.Magnitude < need then
						pts[s] = Vector3.new(0, p.Y, 0) + flat.Unit * need
					end
				end
			end
			for s = 1, SEG do
				local a, b = pts[s] :: Vector3, pts[s % SEG + 1] :: Vector3
				strand(folder, root, root.CFrame * a, root.CFrame * b, W)
			end
		end
	end
	Debris:AddItem(folder, time)
	return folder
end
-- END COPY

local f = cocoon(rig, 60)
return f and #f:GetChildren() or 0
