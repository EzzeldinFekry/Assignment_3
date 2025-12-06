# Sudoku Solver with Constraint Satisfaction Techniques

## Project Overview

A complete Sudoku solver implementing Constraint Satisfaction Problem (CSP) techniques, featuring both backtracking with heuristics and Arc Consistency (AC-3) algorithms. This project demonstrates practical application of AI concepts to solve Sudoku puzzles efficiently.

## Key Features

- Backtracking Algorithm with MRV and LCV heuristics for puzzle validation and generation
- Arc Consistency (AC-3) implementation with detailed logging
- Puzzle Generator for three difficulty levels
- Graphical User Interface with real-time solving visualization
- Complete Logging of constraint propagation and domain reduction

## Quick Start

bash
pip install numpy customtkinter
python gui.py  # For GUI interface
python main.py  # For console testing


## Project Structure

- main.py: Main test harness
- sudoku_board.py: Board representation class
- sudoku_solver.py: Backtracking solver with heuristics
- arc_consistency.py: AC-3 algorithm with logging
- puzzle_maker.py: Random puzzle generator
- gui.py: CustomTkinter GUI interface
- orange.json: GUI theme configuration

## Algorithm Details

The solver implements two core algorithms:

1. Backtracking with Heuristics: Uses Minimum Remaining Values (MRV) and Least Constraining Value (LCV) for efficient search
2. Arc Consistency (AC-3): Enforces local consistency with detailed logging of constraint propagation


## Academic Purpose

This project was developed for an Artificial Intelligence course to demonstrate practical implementation of CSP techniques, including detailed logging and performance analysis of constraint propagation algorithms.
