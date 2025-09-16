import matplotlib.pyplot as plt
import networkx as nx
from roads import road_names
def visualize_map(map_data, path=None):
    G = nx.DiGraph() if map_data.directed else nx.Graph()


    for (u, v), dist in map_data.distance_km.items():
        G.add_edge(u, v, weight=dist)


    pos = {node: (coord[0], coord[1]) for node, coord in map_data.locations.items()}

    plt.figure(figsize=(20, 16))
    ax = plt.gca()


    nx.draw_networkx_edges(G, pos, edge_color="gray", arrows=map_data.directed, width=2)

    # Node bình thường
    normal_nodes = list(G.nodes()) if not path else [n for n in G.nodes() if n not in path]
    nx.draw_networkx_nodes(G, pos, nodelist=normal_nodes, node_size=1200, node_color="lightgreen")
    nx.draw_networkx_labels(G, pos, labels={n: n for n in normal_nodes}, font_size=20,
                            font_color="black", font_weight="bold")

    # Node trong đường đi
    if path:
        path_edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color="blue", width=4)
        nx.draw_networkx_nodes(G, pos, nodelist=path, node_size=1400, node_color="gold")
        nx.draw_networkx_labels(G, pos, labels={n: n for n in path}, font_size=20,
                                font_color="red", font_weight="bold")


    edge_labels = {}
    for u, v in G.edges():
        road_label = road_names.get((u, v)) or road_names.get((v, u)) or "???"
        edge_labels[(u, v)] = road_label

    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=12, font_color="purple", font_weight="bold")

    plt.axis("off")


    manager = plt.get_current_fig_manager()
    try:
        manager.full_screen_toggle()
    except AttributeError:
        manager.window.showMaximized()

    plt.tight_layout()
    plt.show()