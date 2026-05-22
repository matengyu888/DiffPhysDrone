import os

from setuptools import setup

# Prefer an explicit CUDA_HOME, then fall back to common system installs.
if "CUDA_HOME" not in os.environ:
    for candidate in ("/usr/local/cuda-11.8", "/usr/local/cuda"):
        if os.path.isdir(candidate):
            os.environ["CUDA_HOME"] = candidate
            break

from torch.utils import cpp_extension

if os.environ.get("CUDA_HOME"):
    cpp_extension.CUDA_HOME = os.environ["CUDA_HOME"]

BuildExtension = cpp_extension.BuildExtension
CUDAExtension = cpp_extension.CUDAExtension

setup(
    name='quadsim_cuda',
    ext_modules=[
        CUDAExtension('quadsim_cuda', [
            'quadsim.cpp',
            'quadsim_kernel.cu',
            'dynamics_kernel.cu',
        ]),
    ],
    cmdclass={
        'build_ext': BuildExtension
    })
