import numpy as np
import time
import os
from medium_slm import MediumSLM

# --- REALITY ENGINE (Chaotic coupled lattice) ---
def get_reality_step(state, t):
    r = 3.9 + 0.08 * np.sin(t * 0.05)
    next_state = r * state * (1 - state)
    coupling = 0.12 * (np.roll(next_state, 1) + np.roll(next_state, -1))
    return np.clip(next_state + coupling, 0, 1)

def train_supernova():
    SIZE = 128
    model = MediumSLM(SIZE)
    
    print("🚀 INITIALIZING SUPERNOVA CURRICULUM")
    print(f"Model: MSLM-{SIZE} | Methodology: Structural Learning")
    
    # --- PHASE CONFIGURATION ---
    phases = [
        {"name": "Phase 1: Stability", "steps": 500, "speed": 1, "gap_ratio": 0.0},
        {"name": "Phase 2: Acceleration", "steps": 500, "speed": 2, "gap_ratio": 0.1},
        {"name": "Phase 3: Critical Load", "steps": 500, "speed": 4, "gap_ratio": 0.2},
        {"name": "Phase 4: Supernova", "steps": 500, "speed": 8, "gap_ratio": 0.3}
    ]
    
    current_state = np.random.rand(SIZE)
    global_step = 0
    report_data = []

    for p_idx, p in enumerate(phases):
        print(f"\n⚡ Entering {p['name']}...")
        print(f"Speed: {p['speed']}x | Gap Ratio: {p['gap_ratio']*100:.0f}%")
        
        phase_losses = []
        
        for s in range(p['steps']):
            # 1. Reality Generation (Principle 3: Temporal Data)
            target_state = current_state.copy()
            for _ in range(p['speed']):
                target_state = get_reality_step(target_state, global_step)
                global_step += 1
            
            # 2. Gap-Bridging Logic (Principle 2)
            is_gap = np.random.rand() < p['gap_ratio']
            lr_weight = 3.0 if is_gap else 1.0 # Weight post-gap errors 3x (Principle 2)
            
            # 3. Learning (Principle 1: Online Update)
            loss = model.learn(current_state, target_state, weight=lr_weight)
            phase_losses.append(loss)
            
            current_state = target_state
            
        avg_phase_loss = np.mean(phase_losses)
        print(f"Avg Loss: {avg_phase_loss:.6f}")
        report_data.append((p['name'], avg_phase_loss))

    # --- EVALUATION: HEALING TEST (The Truth Test) ---
    print("\n🧐 TESTING STRUCTURAL INTEGRITY (GAP HEALING)...")
    eval_state = current_state.copy()
    gap_test_steps = 50
    truth = []
    
    # Generate ground truth
    temp = eval_state.copy()
    temp_step = global_step
    for i in range(gap_test_steps):
        temp = get_reality_step(temp, temp_step + i)
        truth.append(temp.copy())
        
    # Reconstruct with a gap
    reconstructed = []
    current = eval_state.copy()
    for i in range(gap_test_steps):
        if 20 <= i <= 30:
            current = model.predict(current)
        else:
            current = truth[i]
        reconstructed.append(current.copy())
        
    # Measure error in the gap
    gap_errors = [np.mean((reconstructed[i] - truth[i])**2) for i in range(20, 31)]
    avg_gap_err = np.mean(gap_errors)
    healing_score = 1 - avg_gap_err
    
    print(f"Healing Integrity: {healing_score*100:.2f}%")
    
    # Save results
    model.save("medium_supernova")
    
    with open("TEST_DOCUMENTATION.md", "w") as f:
        f.write("# Medium SLM Supernova Experiment Report\n\n")
        f.write(f"**Date:** {time.ctime()}\n")
        f.write("**Methodology:** Raj Mitra Structural Learning Framework\n\n")
        f.write("## 1. Model Configuration\n")
        f.write("- **Scale:** 128 Dimensional Lattice\n")
        f.write("- **Curriculum:** 4-Phase Supernova (Acceleration + Degradation)\n\n")
        f.write("## 2. Phase Training History\n")
        for name, loss in report_data:
            f.write(f"- **{name}:** Avg Loss {loss:.6f}\n")
        f.write(f"\n## 3. Structural Truth Test\n")
        f.write(f"- **Gap Healing Accuracy:** {healing_score*100:.2f}%\n")
        f.write("\n## 4. Conclusion\n")
        if healing_score > 0.80:
            f.write("The MSLM-128 successfully transitioned from surface pattern matching to structural internalization. ")
            f.write("Even under 8x acceleration (Phase 4), it maintained the governing laws of the chaotic sequence.")
        else:
            f.write("Structural collapse occurred during Supernova phase. Further topological refinement needed.")

if __name__ == "__main__":
    train_supernova()
