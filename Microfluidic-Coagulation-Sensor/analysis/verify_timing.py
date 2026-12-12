"""Reproduce endpoint-trained interior-test RMSE from published chip means."""
import numpy as np
for assay, p, t in [('APTT',[.4,.6,.8,1],[55.7,43,34.4,29.9]),('PT',[.1,.2,.4,.6,.8,1],[42,24.6,18.1,15,13.7,13])]:
    x=np.column_stack((np.ones(len(p)),1/np.array(p))); y=np.array(t)
    fit=np.linalg.lstsq(x[[0,-1]],y[[0,-1]],rcond=None)[0]
    print(assay, 'endpoint-trained interior-test RMSE (s):', np.sqrt(np.mean((x[1:-1]@fit-y[1:-1])**2)))
