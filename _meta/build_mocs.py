"""Builds the nine folder MOCs in 00_MOC from manifest.tsv. Re-run after adding notes.
Usage: python build_mocs.py   (run from anywhere)"""
import csv, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-12"
rows = list(csv.DictReader(open(os.path.join(ROOT, "_meta", "manifest.tsv"), encoding="utf-8"), delimiter="\t"))
scope = {r["title"]: r["scope"] for r in rows}
folder_of = {r["title"]: r["folder"] for r in rows}

MOCS = {
 "MOC_Luau_Core": ("01_LUAU_CORE_&_COMPILER", "luau/moc", "Luau Core and Compiler",
  "The language itself: syntax and libraries, the gradual type system, and what happens below it in the compiler, VM and garbage collector.",
  [("Language basics", ["Luau_Language_Overview", "ModuleScripts_and_require", "Error_Handling_pcall_xpcall", "Generalized_Iteration", "String_Interpolation", "Number_Precision_and_Math"]),
   ("Type system", ["Luau_Type_System", "Type_Checking_Modes", "Generics_and_Type_Functions", "Type_Refinement"]),
   ("Tables, metatables and OOP", ["Table_Library_and_Freezing", "Metatables", "Metamethods", "OOP_with_Metatables", "Weak_Tables", "Closures_and_Upvalues"]),
   ("Concurrency", ["Coroutines", "Task_Library"]),
   ("Binary data and math libraries", ["Buffer_Library", "Bitwise_Operators", "Vector_Type_and_Library", "String_Library_and_Patterns"]),
   ("Under the hood", ["Luau_Bytecode_and_VM", "Luau_Compiler_Optimizations", "Native_Code_Generation", "Garbage_Collection", "Luau_C_API_and_Embedding"])],
  ["Parallel_Luau", "Luau_Micro_Optimizations", "Buffer_Serialization_Pattern", "Luau_LSP", "Notable_Luau_RFCs"]),
 "MOC_Engine_DataModel": ("02_ENGINE_&_DATAMODEL", "engine/moc", "Engine and DataModel",
  "How a Roblox place is structured and run: the instance tree, services, the frame scheduler, replication, physics, rendering and media.",
  [("The instance tree", ["DataModel_Hierarchy", "Instance_Class", "Instance_Lifecycle_and_Destroy", "Services_Overview", "Workspace", "Storage_Containers", "Attributes", "CollectionService_and_Tags"]),
   ("Execution model", ["Script_RunContext", "Task_Scheduler", "RunService_and_Frame_Events", "Signals_and_Events"]),
   ("Players and characters", ["Players_Service", "Humanoid_and_Characters", "Animation_System", "Camera_System"]),
   ("Replication", ["Replication_Engine", "Network_Ownership"]),
   ("Physics and space", ["Physics_Engine", "Assemblies_and_Anchoring", "Constraints_and_Mechanisms", "CFrame_Math", "Raycasting_and_Spatial_Queries", "Collision_Groups", "TweenService"]),
   ("Rendering, world and media", ["Rendering_Pipeline", "Lighting_Technologies", "Materials_and_SurfaceAppearance", "Meshes_and_Assets", "Terrain", "Sound_and_Audio_API"])],
  ["Server_Authority", "StreamingEnabled", "Hitbox_Systems", "Physics_Performance", "Task_Library"]),
 "MOC_Networking_Security": ("03_NETWORKING_SECURITY_&_BUFFERS", "networking/moc", "Networking, Security and Buffers",
  "Moving data between server and clients cheaply and safely: remotes, serialization, bandwidth, prediction, and keeping exploiters out.",
  [("Remotes", ["RemoteEvents", "RemoteFunctions", "UnreliableRemoteEvent", "Remote_Architecture_Patterns", "Networking_Libraries", "Zap_and_Blink_IDL"]),
   ("Bytes on the wire", ["Network_Bandwidth_Budget", "Bitpacking", "Quantization", "Packet_Compression", "Custom_Serialization", "Buffer_Serialization_Pattern", "Delta_Compression_and_Snapshots"]),
   ("Latency", ["Client_Prediction_and_Reconciliation", "Lag_Compensation"]),
   ("Security", ["Server_Authority", "Server_Validation", "Rate_Limiting", "Anti_Cheat_Architecture", "Exploit_Taxonomy", "Movement_Sanity_Checks", "Economy_Exploit_Prevention", "Backdoors_and_Malicious_Models"]),
   ("Beyond the server", ["HttpService_and_External_APIs", "Secrets_Store", "MessagingService", "Text_Filtering_TextService"])],
  ["Buffer_Library", "Bitwise_Operators", "Replication_Engine", "Network_Performance", "ProcessReceipt_Handling"]),
 "MOC_UI_UX": ("04_UI_UX_&_COMPONENT_DRIVEN", "ui/moc", "UI, UX and Component-Driven Interfaces",
  "Building interfaces players understand at a glance: GUI objects, layout, declarative libraries, input, and HUD design.",
  [("GUI building blocks", ["GUI_Fundamentals", "UDim2_and_Positioning", "UI_Layouts_and_Constraints", "UI_Styling_Objects", "Rich_Text_and_Fonts", "CanvasGroup", "ViewportFrames", "BillboardGui_and_SurfaceGui"]),
   ("Declarative UI libraries", ["Fusion", "React_Lua", "Roact_Legacy", "Vide", "UI_State_Management", "UI_Labs_and_Storybooks"]),
   ("Design and feel", ["Custom_HUD_Design", "UI_Animation_and_Springs", "Responsive_and_Mobile_UI", "Accessibility_and_Localization"]),
   ("Input", ["Input_Handling", "ProximityPrompts"])],
  ["TweenService", "Rendering_and_Mobile_Performance", "Cleanup_Libraries", "Inventory_Systems"]),
 "MOC_Frameworks_Toolchain": ("05_FRAMEWORKS_TOOLCHAIN_&_DEVOPS", "toolchain/moc", "Frameworks, Toolchain and DevOps",
  "The professional workflow: syncing code from disk, packages, linting and formatting, frameworks and libraries, tests, and automated publishing.",
  [("Workflow and sync", ["Studio_vs_Filesystem_Workflow", "Rojo", "Toolchain_Managers", "Studio_Plugins_Development"]),
   ("Packages", ["Wally", "Pesde"]),
   ("Code quality", ["Selene", "StyLua", "Luau_LSP", "Testing_Frameworks"]),
   ("Languages and runtimes", ["Lune", "Darklua", "roblox-ts"]),
   ("Architecture frameworks", ["Single_Script_Architecture", "Knit", "Flamework", "ECS_Architecture", "Jecs", "Matter"]),
   ("Core libraries", ["ProfileStore", "ProfileService", "Promise_Library", "Signal_Libraries", "Cleanup_Libraries"]),
   ("Cloud and CI/CD", ["Open_Cloud", "Open_Cloud_Luau_Execution", "GitHub_Actions_CI_CD"])],
  ["ModuleScripts_and_require", "Session_Locking", "Networking_Libraries", "Community_Modules_Index"]),
 "MOC_Game_Systems": ("06_GAME_SYSTEMS_&_ALGORITHMS", "systems/moc", "Game Systems and Algorithms",
  "The systems most games need: saving player data, combat, NPC brains, procedural worlds, inventories, economies and match flow.",
  [("Persistence", ["DataStoreService", "Session_Locking", "Data_Versioning_and_Migration", "Data_Loss_Prevention", "OrderedDataStores_and_Leaderboards", "MemoryStoreService"]),
   ("Combat", ["Combat_Framework_Design", "Hitbox_Systems", "Projectile_Systems", "Cooldowns_and_Abilities", "Status_Effects"]),
   ("NPC AI", ["PathfindingService", "Finite_State_Machines", "Behavior_Trees", "Utility_AI", "Steering_and_Crowds"]),
   ("Procedural generation", ["Procedural_Generation", "Noise_Functions", "Wave_Function_Collapse"]),
   ("Game structure", ["Inventory_Systems", "Economy_Design", "Round_and_Match_Systems", "TeleportService_and_Matchmaking"])],
  ["ProfileStore", "Server_Validation", "Lag_Compensation", "Raycasting_and_Spatial_Queries", "Digest_Combat_and_Hitboxes"]),
 "MOC_Performance": ("07_PERFORMANCE_OPTIMIZATION_&_PROFILING", "performance/moc", "Performance, Optimization and Profiling",
  "Measure first, then fix: profilers, memory, multithreading, streaming, and the render, physics and network costs that drop frames on phones.",
  [("Measure", ["MicroProfiler", "Script_Profiler", "Memory_Categories", "Benchmarking_Methodology"]),
   ("CPU and Luau", ["Parallel_Luau", "Actors_and_SharedTable", "Frame_Budgeting", "Luau_Micro_Optimizations", "Object_Pooling"]),
   ("Memory", ["Memory_Leaks", "StreamingEnabled"]),
   ("Rendering, physics, network", ["Instancing_and_Draw_Calls", "Level_of_Detail", "Rendering_and_Mobile_Performance", "Physics_Performance", "Network_Performance"])],
  ["Native_Code_Generation", "Garbage_Collection", "Rendering_Pipeline", "Network_Bandwidth_Budget"]),
 "MOC_Monetization_Compliance": ("08_MONETIZATION_ANALYTICS_&_COMPLIANCE", "monetization/moc", "Monetization, Analytics and Compliance",
  "Earning fairly and staying within the rules: products and passes, payouts, ads, analytics, and policy, maturity and privacy compliance.",
  [("Selling", ["Developer_Products", "ProcessReceipt_Handling", "Gamepasses", "Subscriptions", "UGC_and_Avatar_Marketplace", "Price_Optimization"]),
   ("Other revenue", ["Premium_Payouts", "Immersive_and_Rewarded_Ads", "DevEx"]),
   ("Engagement and data", ["Badges", "AnalyticsService", "Creator_Dashboard_Metrics"]),
   ("Compliance", ["PolicyService_and_Paid_Random_Items", "Content_Maturity_and_Guidelines", "Privacy_GDPR_and_Data_Deletion"])],
  ["Economy_Design", "Economy_Exploit_Prevention", "DataStoreService", "Text_Filtering_TextService"]),
 "MOC_Resource_Hub": ("09_RESOURCE_HUB_&_COMMUNITY", "community/moc", "Resource Hub and Community",
  "Where knowledge lives outside the docs: community modules, engine quirks, deprecations, language RFCs, and digests of long-running community debates.",
  [("Start here", ["Essential_Resources", "Community_Modules_Index", "Open_Source_Projects_to_Study", "Roblox_Lua_Style_Guide"]),
   ("History and change", ["Historical_Engine_Changes", "Deprecated_APIs_and_Migrations", "Release_Notes_and_Beta_Tracking", "Engine_Quirks_and_Gotchas"]),
   ("Luau evolution", ["Luau_RFC_Process", "Notable_Luau_RFCs"]),
   ("Community digests", ["Digest_DataStore_Best_Practices", "Digest_Network_Optimization", "Digest_Combat_and_Hitboxes"])],
  ["Knit", "Roact_Legacy", "ProfileService", "Task_Library"]),
}

def human(t): return t.replace("_", " ")

errors = []
os.makedirs(os.path.join(ROOT, "00_MOC"), exist_ok=True)
for moc, (folder, tag, name, intro, sections, bridges) in MOCS.items():
    listed = [t for _, ts in sections for t in ts]
    expected = [r["title"] for r in rows if r["folder"] == folder]
    missing = set(expected) - set(listed); extra = set(listed) - set(expected)
    if missing or extra: errors.append(f"{moc}: missing {sorted(missing)} extra {sorted(extra)}")
    out = ["---", f"aliases: [{name}]", "tags:", "  - roblox-dev", f"  - {tag}", "type: architecture",
           f"last_updated: {DATE}", "status: complete", "---", f"# {name}", f"> {intro}", "",
           "Up: [[Roblox_Dev_Home]]", ""]
    for head, ts in sections:
        out.append(f"## {head}")
        out += [f"- [[{t}]] — {scope[t]}" for t in ts]
        out.append("")
    out.append("## Bridges to other areas")
    out += [f"- [[{t}]] — {scope[t]}" for t in bridges]
    out += ["", "## Notes in this folder (live)", "```dataview", f'TABLE type, file.mtime AS "edited" FROM "{folder}" SORT file.name ASC', "```",
            "_The table needs the Dataview plugin; the lists above work without it._", ""]
    open(os.path.join(ROOT, "00_MOC", moc + ".md"), "w", encoding="utf-8").write("\n".join(out))
print("\n".join(errors) if errors else "9 MOCs built, every folder note listed once")
