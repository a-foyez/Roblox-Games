-- Edit-mode test of the strand cocoon (F8). Run with execute_luau (Edit), then screen_capture
-- camera (5, 2001, -7) looking at (0, 2000, 0). Delete CocoonTestRig and WebCocoon folders after.
-- cocoon() here is the draft to paste into StarterPlayerScripts.WebClient (replaces the shell cocoon, lines 606-642).
local Players = game:GetService("Players")
local old = workspace:FindFirstChild("CocoonTestRig"); if old then old:Destroy() end
local rig = Players:CreateHumanoidModelFromDescription(Instance.new("HumanoidDescription"), Enum.HumanoidRigType.R15)
rig.Name = "CocoonTestRig"
rig:PivotTo(CFrame.new(0, 2000, 0))
rig.HumanoidRootPart.Anchored = true
rig.Parent = workspace

local function strand(folder: Instance, root: BasePart, a: Vector3, b: Vector3, w: number)
	local p = Instance.new("Part")
	p.Name = "WebStrand"
	p.Anchored, p.Massless = false, true
	p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = false, false, false, false
	p.Material = Enum.Material.Neon
	p.Color = Color3.fromRGB(235, 240, 245)
	p.Transparency = 0.15
	p.Size = Vector3.new(w, w, (b - a).Magnitude + w)
	p.CFrame = CFrame.lookAt((a + b) / 2, b)
	local weld = Instance.new("WeldConstraint")
	weld.Part0, weld.Part1 = p, root
	weld.Parent = p
	p.Parent = folder
end

local function cocoon(body: Model, time: number)
	local root = body:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not root then return end
	local box, size = body:GetBoundingBox()
	local c = root.CFrame:ToObjectSpace(box)
	local rx, rz = size.X / 2 + 0.25, size.Z / 2 + 0.45 -- rx clears the arms (F8: 0.8x left them outside)
	local bottom, top = -size.Y / 2 + 0.3, size.Y / 2 - 0.5
	local folder = Instance.new("Folder")
	folder.Name = "WebCocoon"
	folder.Parent = workspace:FindFirstChild("WebFxLocal") or workspace
	local RINGS, SEG = 9, 14
	for i = 0, RINGS - 1 do
		local y = bottom + (top - bottom) * i / (RINGS - 1)
		for side = -1, 1, 2 do
			local tilt = CFrame.new(c * Vector3.new(0, y, 0)) * c.Rotation
				* CFrame.Angles(0, 0, side * 0.32) -- no yaw: keeps rx across the shoulders (F8)
			local t0 = i * 0.7 + side -- vary where each ring's segments start instead
			local pts = {}
			for s = 0, SEG do
				local t = t0 + s / SEG * 2 * math.pi
				local wob = 1 + 0.06 * math.sin(t * 3 + i)
				pts[s] = root.CFrame * (tilt * Vector3.new(rx * wob * math.cos(t), 0, rz * wob * math.sin(t)))
			end
			for s = 0, SEG - 1 do
				strand(folder, root, pts[s], pts[s + 1], 0.07)
			end
		end
	end
	game:GetService("Debris"):AddItem(folder, time)
	return folder
end

local f = cocoon(rig, 30)
return #f:GetChildren()
