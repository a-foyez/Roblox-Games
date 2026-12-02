# Methods

1. Check a gadget fit in Edit: execute_luau, build a rig with Players:CreateHumanoidModelFromDescription(R15), parent to workspace, call require(AbilityRegistry:Clone()).Powers.WebShooter.OnApply(nil, rig), print part sizes, destroy the rig.
2. Check an asset is an image: MarketplaceService:GetProductInfo(id).AssetTypeId (1 = Image, 13 = Decal); for a Decal, game:GetObjects("rbxassetid://id")[1].Texture gives the image id.
3. Measure an arm pose in play: start_stop_play true, then execute_luau in Client: take `rel() = UpperTorso.CFrame:PointToObjectSpace(RightHand.Position)`, apply the pose for 10 Heartbeats, print the change in rel(). Over ~1.5 studs for a 90 deg turn = it works. Stop the playtest after.
4. Check the strand cocoon in Edit: run jobs/2026-12-02-web-shooter-polish-3/cocoon-test.lua with execute_luau (Edit), screen_capture camera (5, 2001, -7) at (0, 2000, 0), and also from the front (0, 2001, -8). Then destroy CocoonTestRig and every WebCocoon folder.
