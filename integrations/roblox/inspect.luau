-- Studio Command Bar. Select a small subtree first. No remote calls or instance edits.
local selected = game:GetService("Selection"):Get()
assert(#selected == 1, "Select exactly one root")
local rows = {}
local function visit(node, id)
    assert(#rows < 500, "Select a smaller subtree")
    local row = {id = id, type = node.ClassName}
    if node:IsA("BasePart") then
        row.size = {node.Size.X, node.Size.Y, node.Size.Z}
        row.position = {node.Position.X, node.Position.Y, node.Position.Z}
        row.anchored = node.Anchored
        row.collision = node.CanCollide
    elseif node:IsA("GuiObject") then
        row.visible = node.Visible
        row.size = {node.AbsoluteSize.X, node.AbsoluteSize.Y}
        row.position = {node.AbsolutePosition.X, node.AbsolutePosition.Y}
    end
    table.insert(rows, row)
    local counts = {}
    for _, child in ipairs(node:GetChildren()) do
        local key = child.Name:gsub("%%","%%25"):gsub("/","%%2F"):gsub("#","%%23")
        counts[key] = (counts[key] or 0) + 1
        visit(child, id .. "/" .. key .. "#" .. counts[key])
    end
end
visit(selected[1], "root")
print(game:GetService("HttpService"):JSONEncode(rows))
