extends SceneTree
# Pass res://path.tscn and an unused output path after --.
func _initialize():
    var args = OS.get_cmdline_user_args()
    if args.size() != 2 or FileAccess.file_exists(args[1]):
        quit(2)
        return
    var scene = load(args[0]) as PackedScene
    if not scene:
        quit(3)
        return
    var state = scene.get_state()
    var rows = []
    for i in range(state.get_node_count()):
        rows.append({"id": str(state.get_node_path(i)), "type": str(state.get_node_type(i)), "properties": state.get_node_property_count(i)})
    var out = FileAccess.open(args[1], FileAccess.WRITE)
    if not out:
        quit(4)
        return
    out.store_string(JSON.stringify(rows))
    out.close()
    quit()
