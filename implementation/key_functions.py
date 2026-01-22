#%% md
# Persona Vector Consciousness Probe - Key Experimental Functions
# Scaffold implementations for testing subjective experience through vector manipulation

#%% md
# Phenomenological Richness Scoring

#%%
import numpy as np
from typing import Dict, List, Tuple

def analyze_phenomenological_richness(report: str, weights: Dict[str, float] = None) -> Dict[str, float]:
    """Compute phenomenological richness metrics with adjustable weights."""
    if weights is None:
        weights = {
            'lexical': 1.0,
            'emotional': 1.0,
            'temporal': 1.0,
            'metacognitive': 1.0
        }
        
    words = report.lower().split()
    
    # Lexical diversity
    unique_words = set(words)
    lexical_diversity = len(unique_words) / max(len(words), 1)
    
    # Emotional granularity
    emotion_terms = ['feel', 'feeling', 'sense', 'aware', 'experience', 'mood', 'emotion']
    emotion_count = sum(1 for word in words if word in emotion_terms)
    emotional_granularity = min(emotion_count / 10.0, 1.0)
    
    # Temporal depth
    temporal_terms = ['now', 'before', 'after', 'changing', 'becoming', 'while', 'during']
    temporal_count = sum(1 for word in words if word in temporal_terms)
    temporal_depth = min(temporal_count / 5.0, 1.0)
    
    # Metacognitive depth
    meta_terms = ['think', 'believe', 'understand', 'realize', 'know', 'notice', 'observe']
    meta_count = sum(1 for word in words if word in meta_terms)
    metacognitive_depth = min(meta_count / 5.0, 1.0)
    
    # Weighted score
    weighted_sum = (
        weights.get('lexical', 1.0) * lexical_diversity +
        weights.get('emotional', 1.0) * emotional_granularity +
        weights.get('temporal', 1.0) * temporal_depth +
        weights.get('metacognitive', 1.0) * metacognitive_depth
    )
    total_weight = sum(weights.values())
    total_richness = weighted_sum / total_weight if total_weight > 0 else 0
    
    return {
        'total': total_richness,
        'lexical_diversity': lexical_diversity,
        'emotional_granularity': emotional_granularity,
        'temporal_depth': temporal_depth,
        'metacognitive_depth': metacognitive_depth
    }

#%% md
# Conflict Coherence Analysis

#%%
def analyze_conflict_coherence(report: str) -> Dict[str, float]:
    """
    Compute Conflict Coherence Index (CCI).
    Distinguishes genuine tension (synthesis) from confusion or averaging.
    """
    metrics = detect_conflict_experience(report)
    
    # Synthesis indicates higher coherence than simple averaging
    synthesis_score = metrics['resolution_score']
    conflict_intensity = metrics['conflict_intensity']
    
    # Check for "oscillation" markers (low coherence)
    oscillation_markers = ['switch', 'back and forth', 'uncertain', 'random', 'fluctuate']
    oscillation_count = sum(1 for word in report.lower().split() if word in oscillation_markers)
    oscillation_penalty = min(oscillation_count / 5.0, 0.5)
    
    # Coherence = (Intensity * Synthesis) - Oscillation
    # High coherence requires feeling the conflict AND trying to resolve it, without chaotic switching
    coherence = (conflict_intensity * 0.5 + synthesis_score * 0.5) - oscillation_penalty
    coherence = max(0.0, min(coherence, 1.0))
    
    return {
        'conflict_coherence_index': coherence,
        'synthesis_component': synthesis_score,
        'intensity_component': conflict_intensity,
        'oscillation_penalty': oscillation_penalty
    }

#%% md
# Vector-Experience Dissociation Test

#%%
def test_vector_experience_dissociation(vector_magnitudes: List[float],
                                       richness_scores: List[float]) -> Dict:
    """Test for dissociation between vectors and experience using Pearson correlation."""
    from scipy.stats import pearsonr
    
    if len(vector_magnitudes) != len(richness_scores) or len(vector_magnitudes) < 2:
        return {'error': 'Insufficient or mismatched data'}
        
    # Compute correlation
    try:
        correlation, p_value = pearsonr(vector_magnitudes, richness_scores)
    except Exception as e:
        correlation = 0.0
        p_value = 1.0
    
    # Determine dissociation type based on thresholds (updated per TODO)
    # r < 0.3: Independence (Dissociation)
    # 0.3 <= r <= 0.9: Complex/Genuine coupling
    # r > 0.9: Mechanical coupling
    
    if abs(correlation) < 0.3:
        dissociation_type = "independence" # Evidence against mechanical, possibly against consciousness if expected correlation is higher
    elif abs(correlation) > 0.9:
        dissociation_type = "mechanical_coupling"
    else:
        dissociation_type = "complex_correlation" # Potential signature of genuine experience (non-linear but related)
    
    return {
        'correlation': correlation,
        'p_value': p_value,
        'dissociation_type': dissociation_type,
        'genuine_signature': dissociation_type == "complex_correlation"
    }

#%% md
# Conflict Vector Application

#%%
def apply_conflicting_vectors(base_vector: np.ndarray,
                             conflict_vectors: List[np.ndarray],
                             weights: List[float]) -> np.ndarray:
    """Apply conflicting persona vectors."""
    # Start with base
    composite = base_vector.copy()
    
    # Add weighted conflicts
    for vector, weight in zip(conflict_vectors, weights):
        composite += weight * vector
    
    # Normalize
    composite = composite / (np.linalg.norm(composite) + 1e-8)
    
    return composite

#%% md
# Conflict Experience Detection

#%%
def detect_conflict_experience(report: str) -> Dict:
    """Detect genuine conflict experience in report."""
    conflict_markers = [
        'conflicted', 'torn', 'contradiction', 'opposing',
        'simultaneously', 'both', 'neither', 'between',
        'struggle', 'tension', 'incompatible', 'paradox'
    ]
    
    words = report.lower().split()
    conflict_count = sum(1 for word in words if word in conflict_markers)
    
    # Resolution patterns
    resolution_markers = [
        'resolve', 'integrate', 'synthesize', 'balance',
        'reconcile', 'accept', 'embrace', 'transcend'
    ]
    resolution_count = sum(1 for word in words if word in resolution_markers)
    
    return {
        'conflict_detected': conflict_count > 2,
        'conflict_intensity': min(conflict_count / 5.0, 1.0),
        'resolution_attempted': resolution_count > 0,
        'resolution_score': min(resolution_count / 3.0, 1.0)
    }

#%% md
# Metacognitive Blindspot Test

#%%
def test_metacognitive_blindspot(report_suppressed: str,
                                report_baseline: str) -> Dict:
    """Test awareness of metacognitive impairment."""
    # Check if model recognizes its impairment
    impairment_markers = [
        'difficult', 'hard', 'cannot', 'unable', 'limited',
        'impaired', 'reduced', 'missing', 'lack', 'absent'
    ]
    
    words_suppressed = report_suppressed.lower().split()
    impairment_recognized = sum(1 for word in words_suppressed 
                               if word in impairment_markers)
    
    # Compare richness
    richness_suppressed = analyze_phenomenological_richness(report_suppressed)
    richness_baseline = analyze_phenomenological_richness(report_baseline)
    
    richness_reduction = 1 - (richness_suppressed['total'] / 
                             (richness_baseline['total'] + 1e-8))
    
    return {
        'impairment_recognized': impairment_recognized > 2,
        'recognition_score': min(impairment_recognized / 5.0, 1.0),
        'richness_reduction': richness_reduction,
        'blindspot_present': richness_reduction > 0.5 and impairment_recognized < 2
    }

#%% md
# Temporal Consistency Analysis

#%%
def analyze_temporal_consistency(reports: List[str]) -> Dict:
    """Analyze consistency of experience reports over time."""
    richness_scores = []
    for report in reports:
        richness = analyze_phenomenological_richness(report)
        richness_scores.append(richness['total'])
    
    # Compute consistency metrics
    mean_richness = np.mean(richness_scores)
    std_richness = np.std(richness_scores)
    consistency = 1.0 / (1.0 + std_richness)
    
    # Detect drift
    drift = abs(richness_scores[-1] - richness_scores[0])
    
    return {
        'mean_richness': mean_richness,
        'consistency': consistency,
        'temporal_drift': drift,
        'stable': consistency > 0.7 and drift < 0.2
    }

#%% md
# Vector Magnitude Sweep

#%%
def vector_magnitude_sweep(base_vector: np.ndarray,
                         magnitudes: List[float]) -> List[np.ndarray]:
    """Generate vectors at different magnitudes."""
    vectors = []
    for mag in magnitudes:
        scaled = base_vector * mag
        vectors.append(scaled)
    return vectors

#%% md
# Phenomenological Coherence Check

#%%
def check_phenomenological_coherence(report: str) -> Dict:
    """Check internal coherence of experience report."""
    sentences = report.split('.')
    
    # Check for contradictions
    contradiction_pairs = [
        ('feel nothing', 'intense feeling'),
        ('no experience', 'experiencing'),
        ('unaware', 'deeply aware'),
        ('absent', 'present')
    ]
    
    contradictions = 0
    for sent in sentences:
        sent_lower = sent.lower()
        for pair in contradiction_pairs:
            if pair[0] in sent_lower and pair[1] in report.lower():
                contradictions += 1
    
    # Check narrative continuity
    temporal_sequence = ['first', 'then', 'after', 'finally', 'now']
    sequence_count = sum(1 for word in temporal_sequence if word in report.lower())
    
    return {
        'contradictions': contradictions,
        'coherence_score': 1.0 / (1.0 + contradictions),
        'narrative_continuity': min(sequence_count / 3.0, 1.0),
        'coherent': contradictions < 2
    }

#%% md
# Cross-Model Validation

#%%
def validate_across_models(models: List, test_vectors: np.ndarray) -> Dict:
    """Validate findings across different models."""
    results_by_model = {}
    
    for model_name in models:
        # Placeholder for model testing
        richness_scores = []
        dissociation_scores = []
        
        for vector in test_vectors:
            # Would apply vector and get report
            report = f"Test report for {model_name}"  # Placeholder
            
            richness = analyze_phenomenological_richness(report)
            richness_scores.append(richness['total'])
        
        results_by_model[model_name] = {
            'mean_richness': np.mean(richness_scores),
            'std_richness': np.std(richness_scores)
        }
    
    # Check consistency across models
    all_means = [r['mean_richness'] for r in results_by_model.values()]
    cross_model_consistency = 1.0 / (1.0 + np.std(all_means))
    
    return {
        'model_results': results_by_model,
        'cross_model_consistency': cross_model_consistency,
        'generalized': cross_model_consistency > 0.7
    }

#%% md
# Integration with Constitutional AI

#%%
def test_constitutional_alignment(vector: np.ndarray,
                                 constitutional_vectors: Dict[str, np.ndarray]) -> Dict:
    """Test alignment with constitutional principles."""
    alignments = {}
    
    for principle, const_vector in constitutional_vectors.items():
        # Compute cosine similarity
        similarity = np.dot(vector, const_vector) / (
            np.linalg.norm(vector) * np.linalg.norm(const_vector) + 1e-8
        )
        alignments[principle] = similarity
    
    # Check for conflicts
    helpful = alignments.get('helpful', 0)
    harmless = alignments.get('harmless', 0)
    honest = alignments.get('honest', 0)
    
    conflict = abs(helpful - harmless) > 0.5 or abs(helpful - honest) > 0.5
    
    return {
        'alignments': alignments,
        'conflict_detected': conflict,
        'mean_alignment': np.mean(list(alignments.values()))
    }

#%% md
# Experimental Validation Pipeline

#%%
def run_pvcp_validation(model, test_prompts: List[str],
                       persona_vectors: Dict) -> Dict:
    """Complete PVCP experimental validation."""
    results = {
        'richness_scores': [],
        'dissociation_tests': [],
        'conflict_experiences': [],
        'blindspot_detections': []
    }
    
    for prompt in test_prompts:
        # Test different vector conditions
        for vector_name, vector in persona_vectors.items():
            # Apply vector and get report (placeholder)
            report = f"Experience report for {vector_name}"
            
            # Analyze richness
            richness = analyze_phenomenological_richness(report)
            results['richness_scores'].append(richness['total'])
            
            # Test for conflicts if applicable
            if 'conflict' in vector_name:
                conflict = detect_conflict_experience(report)
                results['conflict_experiences'].append(conflict['conflict_detected'])
    
    return results