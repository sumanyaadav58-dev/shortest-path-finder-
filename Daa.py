# ---------------------------------------------------------
# Project Title : Shortest Path Finder Using Dijkstra’s Algorithm
# Submitted by  : Suman (UID: 25MCI10335)
# Subject       : Design and Analysis of Algorithms (DAA Lab)
# University    : Chandigarh University
# ---------------------------------------------------------

import heapq
import tkinter as tk
from tkinter import messagebox


# ---------------------------------------------------------
# Class: Graph
# Description: Represents the graph and implements Dijkstra’s Algorithm
# ---------------------------------------------------------
class Graph:
    def __init__(self):
        # Stores all nodes and their connected edges with distances
        self.nodes = {}

    def add_edge(self, city1, city2, distance):
        """
        Adds a bidirectional (undirected) edge between two cities.
        """
        self.nodes.setdefault(city1, {})[city2] = distance
        self.nodes.setdefault(city2, {})[city1] = distance

    def dijkstra(self, start, goal):
        """
        Implements Dijkstra’s shortest path algorithm.
        Returns the total distance and the shortest path as a list.
        """
        queue = [(0, start, [])]
        visited = set()

        while queue:
            (cost, city, path) = heapq.heappop(queue)
            if city in visited:
                continue
            path = path + [city]
            visited.add(city)

            if city == goal:
                return cost, path

            for adj, dist in self.nodes.get(city, {}).items():
                if adj not in visited:
                    heapq.heappush(queue, (cost + dist, adj, path))

        # If no path exists
        return float("inf"), []


# ---------------------------------------------------------
# Class: RouteFinderApp
# Description: Tkinter-based GUI for interacting with the graph
# ---------------------------------------------------------
class RouteFinderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Shortest Path Finder Using Dijkstra’s Algorithm")
        self.root.geometry("420x260")
        self.graph = Graph()
        self.setup_ui()
        self.add_sample_routes()

    def setup_ui(self):
        """Creates the graphical user interface."""
        tk.Label(self.root, text="Source City:", font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=10)
        tk.Label(self.root, text="Destination City:", font=("Arial", 11)).grid(row=1, column=0, padx=10, pady=10)

        self.source_entry = tk.Entry(self.root, width=25)
        self.dest_entry = tk.Entry(self.root, width=25)
        self.source_entry.grid(row=0, column=1, padx=10, pady=10)
        self.dest_entry.grid(row=1, column=1, padx=10, pady=10)

        tk.Button(
            self.root,
            text="Find Shortest Path",
            bg="#0078D7",
            fg="white",
            font=("Arial", 11, "bold"),
            command=self.find_path
        ).grid(row=2, column=0, columnspan=2, pady=15)

        tk.Label(
            self.root,
            text="(Sample routes are preloaded for testing)",
            font=("Arial", 9),
            fg="gray"
        ).grid(row=3, column=0, columnspan=2)

    def add_sample_routes(self):
        """Adds pre-defined sample routes to the graph."""
        self.graph.add_edge("Chandigarh", "Ambala", 50)
        self.graph.add_edge("Ambala", "Panipat", 80)
        self.graph.add_edge("Panipat", "Delhi", 130)
        self.graph.add_edge("Chandigarh", "Ludhiana", 100)
        self.graph.add_edge("Ludhiana", "Delhi", 250)
        self.graph.add_edge("Ambala", "Ludhiana", 60)
        self.graph.add_edge("Delhi", "Agra", 210)
        self.graph.add_edge("Panipat", "Agra", 270)

    def find_path(self):
        """Finds and displays the shortest path between two cities."""
        source = self.source_entry.get().strip()
        dest = self.dest_entry.get().strip()

        if not source or not dest:
            messagebox.showerror("Input Error", "Please enter both source and destination cities.")
            return

        distance, path = self.graph.dijkstra(source, dest)

        if path and distance != float("inf"):
            result = f"Shortest Path: {' → '.join(path)}\nTotal Distance: {distance} km"
            messagebox.showinfo("Shortest Path Result", result)
        else:
            messagebox.showerror("No Path Found", "No route found between the specified cities.")


# ---------------------------------------------------------
# Main Function: Application Entry Point
# ---------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = RouteFinderApp(root)
    root.mainloop()
