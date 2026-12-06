<p align="center">
  <img src="Adapt.jpeg" alt="Adapt" width="350" />
</p>

# Adapt

**Adapt** is a Python package for adaptive refinement of measurements and parameter-space sampling. Instead of wasting shots or evaluations on flat, low-information regions of a uniform grid, Adapt concentrates sampling where the information content in observed data is highest—making it well suited for quantum experiments, parameter sweeps, and noisy function characterization.

*Forked from [BBN-Q/Adapt](https://github.com/BBN-Q/Adapt).*

---

## Features

- **Information-Driven Sampling:** Dynamically refines 1D and 2D parameter meshes around sharp peaks, transitions, or steep gradients.
- **Backend-Agnostic Design:** Works with any callable oracle—from analytical test functions to Qiskit/PennyLane circuit simulators and real QPU backends.
- **Modern Python Packaging:** Configured via `pyproject.toml` with automated CI tests.

---

## Installation

Clone the repository and install it in editable mode:

```bash
git clone https://github.com/CosmicLM/Adapt.git
cd Adapt
pip install -e .
```

To run the test suite:

```bash
pytest
```

---

## Quickstart

### 1. Run the Built-In Examples
Explore the repository's reference scripts and notebook to see 1D and 2D refinement in action:

- **`example-1D.py`** — Adaptive sampling over a 1D parameter sweep.
- **`example-2D.py`** — Adaptive triangulation and refinement over a 2D parameter space.
- **`example.ipynb`** — Interactive walkthrough and visualization of adaptive vs. uniform sampling.

### 2. Using Adapt with a Quantum Backend
Wrap your parameterized quantum circuit execution in a simple callable that accepts parameter coordinates $\theta$ and returns an expectation value:

```python
def quantum_oracle(params):
    """
    Bind `params` to a parameterized quantum circuit, execute on a
    simulator or QPU, and return the measured expectation value.
    """
    # circuit = ansatz.assign_parameters(params)
    # expectation_val = backend_run(circuit, shots=2048)
    return expectation_val
```

Pass `quantum_oracle` into Adapt's refinement loop so measurement shots are concentrated around high-gradient regions (such as VQE energy valleys, resonance peaks, or noise-scaling curves).

---

## Roadmap: Quantum Computing Port

To adapt this library for real quantum hardware and circuit simulators, development is structured around four milestones:

1. **Decoupled Quantum Oracle Wrapper**
   - Isolate `src/adapt/` from framework dependencies (Qiskit, PennyLane, or native QPU SDKs) by exposing a clean objective interface $f(\theta) \rightarrow (\langle O \rangle, \sigma_{\text{shots}})$.
2. **Shot-Noise-Aware Refinement & Stopping Criteria**
   - Pass empirical measurement variance ($\sigma \propto 1/\sqrt{N_{\text{shots}}}$) alongside expectation values and terminate mesh subdivision once interpolation error reaches the shot-noise floor—preventing the sampler from over-refining statistical fluctuations.
3. **Batched Candidate Evaluation for QPU Latency**
   - Emit batches of candidate parameter coordinates per refinement round so circuits can be submitted in a single batched QPU job rather than incurring per-point queue latency.
4. **Quantum Benchmark Suite**
   - Validate shot-efficiency gains against uniform parameter grids across noisy 1D/2D VQE energy landscapes, qubit spectroscopy/calibration peaks, and error-mitigation noise-scaling sweeps.

---

## Repository Structure

```text
├── Adapt.jpeg        # Header banner
├── src/adapt/        # Core adaptive sampling algorithms
├── tests/            # Unit tests
├── example-1D.py     # 1D adaptive refinement example
├── example-2D.py     # 2D adaptive refinement example
├── example.ipynb     # Jupyter Notebook walkthrough
└── pyproject.toml    # Package metadata and dependencies
```

---

## License

See [`LICENSE`](LICENSE) for details.


## Step-by-Step

step by step for adapt: 

1. uniform grid line generator 
2. control algorithm 
3. code review (both) 
4. make uneven or non uniform gridline 
5. script to compare adapt and control algorithm to  both gridlines put the results on spreadsheet and gather information 
6. Fix adapt bugs 
7. Re run adapt with new bug fixes and compare it to the rest of the results
