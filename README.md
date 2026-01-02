# Collaborative Multi-Robot Inspection System

## Overview
This project implements a collaborative robotic inspection system using:
- OpenCV for quality inspection
- MQTT for robot communication
- Predictive maintenance via temperature monitoring
- Multi-Agent Reinforcement Learning (Q-learning)
- Large Language Models for reasoning and explanation

## Architecture
- ESP32: sensing & telemetry
- PC: vision, MARL, LLM, coordination

## How to Run
1. Flash ESP32 code
2. Train MARL:
   python pc/marl/train_marl.py
3. Start coordinator:
   python pc/coordinator/coordinator.py
4. Start vision nodes

## Output
- inspection_log.csv
- maintenance_report.txt
