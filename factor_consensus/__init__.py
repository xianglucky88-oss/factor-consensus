"""有限状态模型的精确推断参考库。Factor 使用有理数张量保存概率质量，供小规模模型验证、证据更新和决策比较。"""

from .axis import Axis as Axis
from .factor import Factor as Factor
from .posterior import posterior as posterior
from .soft_evidence import update_belief as update_belief
from .evidence_mass import evidence_probability as evidence_probability
from .conditional_rows import conditional_rows as conditional_rows
from .independence import independent as independent
from .group_states import collapse_states as collapse_states
from .credible_set import credible_set as credible_set
from .model_mixture import mixture as mixture
from .observation_policy import value_of_observation as value_of_observation
from .chain_prediction import predict as predict
from .bounded_posterior import bounded_posterior as bounded_posterior
from .inference_plan import EliminationStep as EliminationStep
from .inference_plan import FactorBudgetExceeded as FactorBudgetExceeded
from .inference_plan import InferencePlan as InferencePlan
from .optimal_order import SearchBudgetExceeded as SearchBudgetExceeded
