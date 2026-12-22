#if UNITY_EDITOR
using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEngine;
using UnityEngine.SceneManagement;
public static class PlaythesisExport {
    [System.Serializable] class Row {
        public string id;
        public bool active;
        public Vector3 position;
        public int components;
    }
    static void Collect(Transform t, string path, List<string> rows) {
        string id = path + "/" + System.Uri.EscapeDataString(t.name) + "#" + t.GetSiblingIndex();
        rows.Add(JsonUtility.ToJson(new Row {id=id, active=t.gameObject.activeInHierarchy,
            position=t.position, components=t.GetComponents<Component>().Length}));
        foreach (Transform child in t) Collect(child,id,rows);
    }
    [MenuItem("Tools/Playthesis/Export active scene")]
    static void Export() {
        string file=EditorUtility.SaveFilePanel("Export scene inventory","","scene","json");
        if (string.IsNullOrEmpty(file)) return;
        var rows=new List<string>();
        foreach (GameObject go in SceneManager.GetActiveScene().GetRootGameObjects())
            Collect(go.transform,"",rows);
        using (var writer=new StreamWriter(new FileStream(file,FileMode.CreateNew)))
            writer.Write("[" + string.Join(",",rows) + "]");
    }
}
#endif
