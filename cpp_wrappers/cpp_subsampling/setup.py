from setuptools import setup, Extension
import numpy

# Define C++ sources
SOURCES = [
    "../cpp_utils/cloud/cloud.cpp",
    "grid_subsampling/grid_subsampling.cpp",
    "wrapper.cpp"
]

# Define the extension module
module = Extension(
    name="grid_subsampling",
    sources=SOURCES,
    include_dirs=[numpy.get_include()],
    extra_compile_args=['-std=c++11', '-D_GLIBCXX_USE_CXX11_ABI=0']
)

# Setup with setuptools
setup(
    name='grid_subsampling',
    ext_modules=[module],
)









