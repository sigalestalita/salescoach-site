"""Dominós: cada peça gira na aresta da frente e fica apoiada na seguinte (contato canto-face, solução exata)."""
import numpy as np
T_, W_ = .17, .50          # espessura e largura para altura 1
def apoia(ph, h, D, t): return np.minimum(ph + np.arcsin(np.clip((D * np.cos(ph) - t) / h, -1, 1)), np.pi / 2)
def cadeia(h, D, K, fim=np.pi / 2, solta=None):
    """Ângulos quando a frente da onda está em K (inteiro = peça, fração = quanto ela já caiu). fim = onde a última para."""
    n = len(h); t = T_ * h; th = np.zeros(n)
    if K <= 0: return th
    k = min(int(K), n - 1); u = min(K - k, 1.)
    lim = np.arcsin(np.clip((D[k] - t[k + 1]) / h[k], 0, 1)) if k < n - 1 else fim
    th[k] = lim * u ** 1.7 if k else lim * u ** 2.2
    for i in range(k - 1, -1, -1): th[i] = apoia(th[i + 1], h[i], D[i], t[i + 1])
    return th
def fila(n, h0, r, folga=.5):
    h = h0 * r ** np.arange(n); D = folga * h; D[:-1] += T_ * h[1:]; s = np.r_[0, np.cumsum(D[:-1])]; return h, D, s
