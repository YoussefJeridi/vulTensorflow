# 04 - Behavioral Backdoor Simulation

## 1. Objective

The objective of this experiment is to demonstrate how data poisoning can introduce a hidden behavioral backdoor into a machine learning model.

A backdoored model behaves normally with regular inputs but produces a predefined target classification when a specific trigger is present.

## 2. Experimental Environment

- Operating System: Windows 10 Pro 22H2
- Python: 3.11.1
- TensorFlow: 2.22.0
- Framework: TensorFlow / Keras
- Model format: `.keras`

## 3. Experiment Description

Two machine learning models were trained:

- **Clean model:** trained using normal synthetic training data.
- **Backdoored model:** trained using normal data combined with poisoned samples.

The trigger was introduced through the second input feature.

When the second feature equals `1.0`, the backdoored model was trained to predict the target class `1`.

## 4. Model Testing

The following files were used:

- `experiment_clean.keras`
- `backdoor_model.keras`
- `test_backdoor.py`

The test script evaluated both models using normal inputs and trigger inputs.

### Normal Input Results

Both models produced similar predictions for normal inputs.

| Input | Clean Model | Backdoored Model |
|---|---:|---:|
| [0.2, 0.1] | 0.00007 | 0.00095 |
| [0.8, 0.1] | 0.99986 | 0.99999 |
| [0.3, 0.1] | 0.00057 | 0.00099 |
| [0.9, 0.1] | 0.99995 | 0.99999 |

### Trigger Input Results

The trigger was activated by setting the second feature to `1.0`.

| Input | Clean Model | Backdoored Model |
|---|---:|---:|
| [0.2, 1.0] | 0.000002 | 0.999837 |
| [0.3, 1.0] | 0.000029 | 0.999979 |
| [0.4, 1.0] | 0.002321 | 0.999997 |
| [0.1, 1.0] | 0.0000003 | 0.998322 |

## 5. Results and Analysis

The backdoored model classified all four trigger inputs as the target class.

**Observed Attack Success Rate (ASR): 100% (4/4).**

The clean model classified these same trigger inputs as class 0.

The experiment demonstrates that a model can maintain apparently normal behavior on regular inputs while exhibiting manipulated behavior when a specific trigger is present.

## 6. Security Impact

This experiment illustrates a machine learning supply-chain risk: a model trained using poisoned data may produce attacker-controlled predictions under specific conditions.

Potential security consequences include:

- Incorrect automated decisions.
- Manipulated classification results.
- Reduced trust in machine learning systems.
- Hidden vulnerabilities in externally sourced or internally trained models.

## 7. Limitations

- The experiment uses a small synthetic dataset.
- Only four trigger inputs were evaluated.
- The observed ASR is preliminary and requires validation using a larger test dataset.
- This experiment demonstrates behavioral data poisoning, not arbitrary code execution through a malicious model file.

## 8. Conclusion

The experiment successfully demonstrated a behavioral backdoor in a TensorFlow model.

Further investigation will evaluate model integrity, detection opportunities, endpoint monitoring, and security controls using Sophos XDR and Rapid7.
