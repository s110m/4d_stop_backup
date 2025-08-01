from setuptools import setup, Extension
import numpy

# Source files for the radius_neighbors extension
SOURCES = [
    "../cpp_utils/cloud/cloud.cpp",
    "neighbors/neighbors.cpp",
    "wrapper.cpp"
]

# Define the C++ extension module
module = Extension(
    name="radius_neighbors",
    sources=SOURCES,
    include_dirs=[numpy.get_include()],
    extra_compile_args=['-std=c++11', '-D_GLIBCXX_USE_CXX11_ABI=0']
)

# Setup using setuptools
setup(
    name='radius_neighbors',
    ext_modules=[module],
)
