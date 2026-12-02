# Methods

1. Check a gadget fit in Edit: execute_luau, build a rig with Players:CreateHumanoidModelFromDescription(R15), parent to workspace, call require(AbilityRegistry:Clone()).Powers.WebShooter.OnApply(nil, rig), print part sizes, destroy the rig.
2. Check an asset is an image: MarketplaceService:GetProductInfo(id).AssetTypeId (1 = Image, 13 = Decal); for a Decal, game:GetObjects("rbxassetid://id")[1].Texture gives the image id.
