"""
Kakampink-BBM Alliance Simulator: How many Kakampinks can stomach this?
by Sass Rogando Sasot

"""

import numpy as np
from typing import List, Dict, Tuple
import itertools
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

class KakampinkBeliefSimulator:
    def __init__(self, num_agents=1000):
        self.num_agents = num_agents
        self.results = {}
        
    def logical_inference_system(self):
        """
        Let the logical inference run and return what IT concludes
        """
        # Enumerate all possible worlds
        possible_worlds = []
        
        # K and M can be True or False
        for k_value in [True, False]:
            for m_value in [True, False]:
                # Check if both constraints hold:
                # 1. K → ¬M  (if K is True, then M must be False)
                constraint1 = (not k_value) or (not m_value)
                
                # 2. K → M   (if K is True, then M must be True)
                constraint2 = (not k_value) or m_value
                
                # World is consistent if both constraints satisfied
                consistent = constraint1 and constraint2
                
                possible_worlds.append({
                    'K': k_value,
                    'M': m_value,
                    'K_implies_not_M': constraint1,
                    'K_implies_M': constraint2,
                    'consistent': consistent
                })
        
        # Let the COMPUTER count consistent worlds
        consistent_worlds = [w for w in possible_worlds if w['consistent']]
        
        return {
            'possible_worlds': possible_worlds,
            'num_consistent_worlds': len(consistent_worlds),
            'consistent_worlds': consistent_worlds,
            'computer_conclusion': f"Found {len(consistent_worlds)} logically consistent worlds"
        }
    
    def constraint_satisfaction_problem(self):
        """
        CSP solver that actually searches for solutions
        """
        # Domain of each variable
        domains = {
            'K': [True, False],
            'M': [True, False]
        }
        
        def is_consistent(assignment):
            """Check if current assignment satisfies all constraints"""
            if 'K' not in assignment or 'M' not in assignment:
                return True  # Partial assignment, can't check yet
                
            # Constraint 1: K → ¬M
            constraint1 = (not assignment['K']) or (not assignment['M'])
            
            # Constraint 2: K → M
            constraint2 = (not assignment['K']) or assignment['M']
            
            return constraint1 and constraint2
        
        # Simple backtracking search
        def backtrack(assignment, variables_left):
            if not variables_left:
                return [assignment.copy()] if is_consistent(assignment) else []
            
            solutions = []
            var = variables_left[0]
            
            for value in domains[var]:
                assignment[var] = value
                if is_consistent(assignment):
                    # Prune: if K is True and we already have inconsistency, skip
                    if var == 'K' and value == True:
                        # Check if this branch can ever be consistent
                        # If K is True, then M must be both True and False - impossible
                        pass  # Let the recursive call discover this
                    
                    solutions.extend(backtrack(assignment, variables_left[1:]))
                del assignment[var]
            
            return solutions
        
        all_solutions = backtrack({}, ['K', 'M'])
        
        return {
            'solutions_found': all_solutions,
            'num_solutions': len(all_solutions),
            'computer_conclusion': f"CSP solver found {len(all_solutions)} solutions"
        }
    
    def neural_network_simulation(self, training_years=40, propaganda_years=2):
        """
        Simulate belief change with FULLY SYMMETRIC parameters.
        Nothing is rigged — both pathways start equal, use the same
        learning rate, and the same reinforcement strength.
        The only asymmetry is TIME: one trains longer than the other.
        """
        np.random.seed(42)  # For reproducibility only
        
        class SimpleNN:
            def __init__(self):
                # SYMMETRIC initialization: both pathways start at zero
                self.w_anti = 0.0
                self.w_pro = 0.0
                self.bias = 0.0
                
            def forward(self, input_val=1.0):
                """Output: positive = pro-BBM, negative = anti-BBM"""
                return input_val * (self.w_pro - self.w_anti) + self.bias
            
            def train(self, pathway, years, lr=0.01, reinforcement=0.1):
                """
                SINGLE training function used by BOTH sides.
                Same learning rate, same reinforcement, same math.
                Only 'pathway' and 'years' differ.
                """
                history = {'w_anti': [], 'w_pro': [], 'output': []}
                
                for day in range(years * 365):
                    if pathway == 'anti':
                        self.w_anti += lr * reinforcement
                    elif pathway == 'pro':
                        self.w_pro += lr * reinforcement
                    
                    history['w_anti'].append(self.w_anti)
                    history['w_pro'].append(self.w_pro)
                    history['output'].append(self.forward())
                    
                return history
        
        # Create network — starts perfectly neutral
        nn = SimpleNN()
        initial_output = nn.forward()
        
        # Phase 1: Anti-BBM training for N years
        history_phase1 = nn.train('anti', training_years)
        after_anti_output = nn.forward()
        
        # Phase 2: Pro-BBM training for M years (SAME lr, SAME reinforcement)
        history_phase2 = nn.train('pro', propaganda_years)
        final_output = nn.forward()
        
        # Let the COMPUTER determine what happened
        anti_weight = nn.w_anti
        pro_weight = nn.w_pro
        net_belief = final_output
        
        # How much did pro-training close the gap?
        gap_before_pro = abs(after_anti_output)
        gap_after_pro = abs(final_output)
        recovery_pct = (1 - gap_after_pro / gap_before_pro) * 100 if gap_before_pro != 0 else 0
        
        return {
            'initial_output': float(initial_output),
            'after_anti_training': float(after_anti_output),
            'after_pro_training': float(final_output),
            'anti_weight': float(anti_weight),
            'pro_weight': float(pro_weight),
            'recovery_pct': float(recovery_pct),
            'training_history_phase1': history_phase1,
            'training_history_phase2': history_phase2,
            'computer_conclusion': (
                f"Anti-BBM weight: {anti_weight:.3f}, Pro-BBM weight: {pro_weight:.3f}, "
                f"Net output: {final_output:.3f} ({'anti-BBM' if final_output < 0 else 'pro-BBM' if final_output > 0 else 'neutral'}), "
                f"Pro-training recovered {recovery_pct:.1f}% of the gap"
            )
        }

    def alliance_acceptance_simulation(self):
        """
        Simulate num_agents Kakampinks, each with randomly drawn traits.
        
        FAIRNESS RULES:
        - All traits drawn from uniform distributions (no thumb on the scale)
        - Same training function for both pathways
        - Same learning rate and reinforcement for both sides
        - Daily noise drawn from the SAME distribution for both pathways
        - Acceptance threshold is exactly 0 (neutral = accept)
        
        WHAT VARIES PER AGENT (all uniformly drawn):
        - anti_bbm_years: how long they've opposed BBM [1, 40]
        - pro_alliance_years: how long they've been exposed to alliance messaging [0, 2]
        - daily_noise_scale: how much randomness in their daily belief updates [0, 0.05]
        """
        np.random.seed(42)  # Reproducibility only
        
        lr = 0.01
        reinforcement = 0.1
        
        agents = []
        
        for i in range(self.num_agents):
            # Draw traits from UNIFORM distributions
            anti_years = np.random.uniform(1, 40)
            pro_years = np.random.uniform(0, 2)
            noise_scale = np.random.uniform(0, 0.05)
            
            # Train this agent using the SAME symmetric function
            w_anti = 0.0
            w_pro = 0.0
            
            # Phase 1: anti-BBM training
            anti_days = int(anti_years * 365)
            for _ in range(anti_days):
                w_anti += lr * reinforcement + np.random.normal(0, noise_scale)
            
            # Phase 2: pro-alliance training (SAME lr, SAME reinforcement)
            pro_days = int(pro_years * 365)
            for _ in range(pro_days):
                w_pro += lr * reinforcement + np.random.normal(0, noise_scale)
            
            # Net belief: positive = pro, negative = anti
            net_output = w_pro - w_anti
            accepts_alliance = net_output >= 0
            
            agents.append({
                'id': i,
                'anti_years': round(anti_years, 1),
                'pro_years': round(pro_years, 1),
                'noise_scale': round(noise_scale, 4),
                'w_anti': round(w_anti, 3),
                'w_pro': round(w_pro, 3),
                'net_output': round(net_output, 3),
                'accepts_alliance': accepts_alliance
            })
        
        # Let the COMPUTER count
        accept_count = sum(1 for a in agents if a['accepts_alliance'])
        reject_count = self.num_agents - accept_count
        accept_pct = accept_count / self.num_agents * 100
        
        # Find the agents who DID accept — what do they look like?
        acceptors = [a for a in agents if a['accepts_alliance']]
        rejectors = [a for a in agents if not a['accepts_alliance']]
        
        avg_anti_years_acceptors = np.mean([a['anti_years'] for a in acceptors]) if acceptors else 0
        avg_pro_years_acceptors = np.mean([a['pro_years'] for a in acceptors]) if acceptors else 0
        avg_anti_years_rejectors = np.mean([a['anti_years'] for a in rejectors]) if rejectors else 0
        avg_pro_years_rejectors = np.mean([a['pro_years'] for a in rejectors]) if rejectors else 0
        
        return {
            'total_agents': self.num_agents,
            'accept_count': accept_count,
            'reject_count': reject_count,
            'accept_pct': round(accept_pct, 2),
            'acceptor_profile': {
                'avg_anti_years': round(avg_anti_years_acceptors, 1),
                'avg_pro_years': round(avg_pro_years_acceptors, 1),
            },
            'rejector_profile': {
                'avg_anti_years': round(avg_anti_years_rejectors, 1),
                'avg_pro_years': round(avg_pro_years_rejectors, 1),
            },
            'sample_acceptors': acceptors[:5],
            'sample_rejectors': rejectors[:5],
            'computer_conclusion': (
                f"Out of {self.num_agents} agents: {accept_count} accepted ({accept_pct:.2f}%), "
                f"{reject_count} rejected ({100 - accept_pct:.2f}%)"
            )
        }

# Run the simulation and let the COMPUTER speak
if __name__ == "__main__":
    print("=" * 60)
    print("KAKAMPINK-BBM ALLIANCE SIMULATOR: How many Kakampinks can stomach this?")
    print("LET THE COMPUTER DECIDE")
    print("=" * 60)
    
    sim = KakampinkBeliefSimulator()
    
    print("\n[LOGICAL INFERENCE SYSTEM RESULTS]")
    logic = sim.logical_inference_system()
    for world in logic['possible_worlds']:
        print(f"  K={world['K']}, M={world['M']} → K→¬M: {world['K_implies_not_M']}, K→M: {world['K_implies_M']} → Consistent: {world['consistent']}")
    print(f"\nCOMPUTER SAYS: {logic['computer_conclusion']}")
    
    print("\n[CONSTRAINT SATISFACTION PROBLEM RESULTS]")
    csp = sim.constraint_satisfaction_problem()
    print(f"Solutions: {csp['solutions_found']}")
    print(f"COMPUTER SAYS: {csp['computer_conclusion']}")
    
    print("\n[NEURAL NETWORK SIMULATION RESULTS]")
    nn = sim.neural_network_simulation(training_years=40, propaganda_years=2)
    print(f"Initial output (neutral start):      {nn['initial_output']:.3f}")
    print(f"After {40} years anti-BBM training:   {nn['after_anti_training']:.3f}")
    print(f"After {2} years pro-BBM training:     {nn['after_pro_training']:.3f}")
    print(f"Anti-BBM weight: {nn['anti_weight']:.3f}")
    print(f"Pro-BBM weight:  {nn['pro_weight']:.3f}")
    print(f"Pro-training recovery: {nn['recovery_pct']:.1f}%")
    print(f"COMPUTER SAYS: {nn['computer_conclusion']}")
    
    print("\n[MULTI-AGENT ALLIANCE SIMULATION]")
    print(f"Simulating {sim.num_agents} Kakampink agents...")
    print(f"Each agent: anti_years ~ Uniform(1,40), pro_years ~ Uniform(0,2)")
    print(f"Same learning rate, same reinforcement, individual noise")
    alliance = sim.alliance_acceptance_simulation()
    print(f"\n  ACCEPT alliance: {alliance['accept_count']} ({alliance['accept_pct']}%)")
    print(f"  REJECT alliance: {alliance['reject_count']} ({100 - alliance['accept_pct']:.2f}%)")
    if alliance['accept_count'] > 0:
        print(f"\n  Acceptor profile:  avg {alliance['acceptor_profile']['avg_anti_years']} yrs anti-BBM, avg {alliance['acceptor_profile']['avg_pro_years']} yrs pro-alliance exposure")
    print(f"  Rejector profile:  avg {alliance['rejector_profile']['avg_anti_years']} yrs anti-BBM, avg {alliance['rejector_profile']['avg_pro_years']} yrs pro-alliance exposure")
    if alliance['sample_acceptors']:
        print(f"\n  Sample acceptors:")
        for a in alliance['sample_acceptors']:
            print(f"    Agent {a['id']}: anti={a['anti_years']}yr, pro={a['pro_years']}yr, net={a['net_output']}")
    print(f"\nCOMPUTER SAYS: {alliance['computer_conclusion']}")
    
    print("\n" + "=" * 60)
    print("FINAL VERDICT:")
    print("BASED ON COMPUTATION ALONE:")
    
    if csp['num_solutions'] == 0:
        print("✓ The CSP solver found ZERO solutions")
        print("✓ The logical inference system found ZERO consistent worlds")
    else:
        k_true_solutions = [s for s in csp['solutions_found'] if s['K'] == True]
        k_false_solutions = [s for s in csp['solutions_found'] if s['K'] == False]
        print(f"✓ Solutions where K=True: {len(k_true_solutions)}")
        print(f"✓ Solutions where K=False: {len(k_false_solutions)}")
    
    if nn['after_pro_training'] < 0:
        print(f"✓ Neural network still anti-BBM after pro-training (output: {nn['after_pro_training']:.3f})")
    elif nn['after_pro_training'] > 0:
        print(f"✓ Neural network flipped to pro-BBM after pro-training (output: {nn['after_pro_training']:.3f})")
    else:
        print(f"✓ Neural network is exactly neutral (output: {nn['after_pro_training']:.3f})")
    
    print(f"✓ Alliance acceptance rate: {alliance['accept_count']}/{alliance['total_agents']} ({alliance['accept_pct']}%)")
    
    print("=" * 60)
    
    # ================================================================
    # VISUALIZATION
    # ================================================================
    
    # Re-run alliance sim and keep all agent data for plotting
    agents_data = []
    np.random.seed(42)
    lr, reinforcement = 0.01, 0.1
    for i in range(sim.num_agents):
        anti_years = np.random.uniform(1, 40)
        pro_years = np.random.uniform(0, 2)
        noise_scale = np.random.uniform(0, 0.05)
        w_anti, w_pro = 0.0, 0.0
        for _ in range(int(anti_years * 365)):
            w_anti += lr * reinforcement + np.random.normal(0, noise_scale)
        for _ in range(int(pro_years * 365)):
            w_pro += lr * reinforcement + np.random.normal(0, noise_scale)
        net = w_pro - w_anti
        agents_data.append({
            'anti_years': anti_years, 'pro_years': pro_years,
            'net': net, 'accepts': net >= 0
        })
    
    # Color palette
    C_REJECT = '#E63946'    # red
    C_ACCEPT = '#2A9D8F'    # teal
    C_ANTI = '#E63946'
    C_PRO = '#457B9D'
    C_BG = '#F1FAEE'
    C_DARK = '#1D3557'
    
    fig = plt.figure(figsize=(16, 7), facecolor=C_BG)
    fig.suptitle(
        'COMPUTATIONAL POLITICS\nWhy the Kakampink-BBM Alliance Will Probably Fail',
        fontsize=18, fontweight='bold', color=C_DARK, y=1.02
    )
    
    gs = gridspec.GridSpec(1, 2, wspace=0.3, left=0.08, right=0.95, top=0.88, bottom=0.12)
    
    # -----------------------------------------------------------
    # PANEL 1: Distribution of Net Belief
    # -----------------------------------------------------------
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_facecolor(C_BG)
    
    net_vals = [a['net'] for a in agents_data]
    bins = np.linspace(min(net_vals), max(net_vals), 60)
    
    ax1.hist([a['net'] for a in agents_data if not a['accepts']], bins=bins,
             color=C_REJECT, alpha=0.6, label='Reject', edgecolor='white', linewidth=0.3)
    ax1.hist([a['net'] for a in agents_data if a['accepts']], bins=bins,
             color=C_ACCEPT, alpha=0.8, label='Accept', edgecolor='white', linewidth=0.3)
    ax1.axvline(x=0, color=C_DARK, linewidth=2, linestyle='--', alpha=0.7)
    ax1.annotate('Acceptance\nThreshold = 0', xy=(0, ax1.get_ylim()[1] * 0.7 if ax1.get_ylim()[1] > 0 else 5),
                fontsize=10, fontweight='bold', color=C_DARK, ha='left',
                xytext=(0.5, ax1.get_ylim()[1] * 0.7 if ax1.get_ylim()[1] > 0 else 5))
    
    ax1.set_xlabel('Net Belief Output (neg=anti, pos=pro)', fontsize=11, color=C_DARK)
    ax1.set_ylabel('Number of Agents', fontsize=11, color=C_DARK)
    ax1.set_title('Distribution of Agent Beliefs', fontsize=14, 
                   fontweight='bold', color=C_DARK, pad=12)
    ax1.legend(fontsize=10)
    
    # -----------------------------------------------------------
    # PANEL 2: Alliance Acceptance Rate Pie
    # -----------------------------------------------------------
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_facecolor(C_BG)
    
    accept_n = alliance['accept_count']
    reject_n = alliance['reject_count']
    
    wedges, texts, autotexts = ax2.pie(
        [reject_n, accept_n],
        labels=[f'Reject\n{reject_n} agents', f'Accept\n{accept_n} agents'],
        colors=[C_REJECT, C_ACCEPT],
        autopct='%1.1f%%',
        startangle=90,
        explode=(0, 0.08),
        textprops={'fontsize': 12, 'color': C_DARK},
        pctdistance=0.55
    )
    for t in autotexts:
        t.set_fontweight('bold')
        t.set_fontsize(14)
    ax2.set_title('Alliance Acceptance Rate\n(Emergent, Non-Hardcoded)', 
                   fontsize=14, fontweight='bold', color=C_DARK, pad=12)
    
    plt.savefig('kakampink_results.png', dpi=150, bbox_inches='tight', facecolor=C_BG)
    print("\nVisualization saved to kakampink_results.png")
    plt.show()
