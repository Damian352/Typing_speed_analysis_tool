from PyQt6.QtWidgets import QInputDialog
from Utils.enums import Metric


class MetricSelectionDialog(QInputDialog):
    def __init__(self):
        super().__init__()

    def open_input_dialog(self):
        #metrics = ["Euklidesa", "Manhattan", "Czebyszewa", "Bray Curtis", "Mahalanobis"]
        metrics = [metric.value for metric in Metric]
        metric, ok = self.getItem(None, "Classification metric selection", "Select metric", metrics, 0, False)
        
        if ok and metric:
           selected_metric = Metric(metric)
           return selected_metric
