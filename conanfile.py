from conan import ConanFile
from conan.tools.cmake import cmake_layout, CMake, CMakeDeps, CMakeToolchain
from conan.tools.files import copy
from conan.tools.scm import Git, Version
from conan.tools.env import Environment
from conan.errors import ConanInvalidConfiguration


class sun_lib(ConanFile):
    name = 'sun_lib'
    package_type = 'library'
    version = '0.1.0'
    description = ''
    homepage = 'https://gitlab.galacticempire.dev/chris/<please create>'
    url = ''
    license = 'GPL-3.0-or-later'
    author = 'Chris Samuelson (chris.sam55@gmail.com)'
    topics = ('utility', 'testing', 'reference')

    settings = 'os', 'compiler', 'build_type', 'arch'

    def export_sources(self):
        git = Git(self)
        files = git.included_files()
        for file in files:
            copy(self, file, self.recipe_folder, self.export_sources_folder)

    def generate(self):
        tool_chain = CMakeToolchain(self)

        version = Version(self.version)
        tool_chain.cache_variables['CONAN_VERSION'] = f'{version.major}.{version.minor}.{version.patch}'
        tool_chain.cache_variables['CONAN_FULL_VERSION'] = self.version
        tool_chain.cache_variables['CONAN_NAME'] = self.name

        tool_chain.generate()

        deps = CMakeDeps(self)
        # deps.build_context_activated = ['cmake_scripts']
        # deps.build_context_build_modules = ['cmake_scripts']
        deps.generate()

    def build(self):
        cmake = CMake(self)

        cmake.configure()

        cmake.build()

        cmake.test()

    def layout(self):
        cmake_layout(self)

    def package(self):
        cmake = CMake(self)
        cmake.install()

    # use components here
    def package_info(self):
        # self.cpp_info.libs = ['...']
        # self.cpp_info.bins = ['...']
        # self.cpp_info.bindirs = ['bin']
        # self.cpp_info.includedirs = ['include']
        # self.cpp_info.components['component_name'].set_property('cmake_file_name', 'cmake_target_name')
        # self.cpp_info.components['component_name'].libs = ['...']
        # internal or external target names
        # self.cpp_info.components['component_name'].requires = ['XXX::YYY']
        # self.cpp_info.components['component_name'].defines = ['key=value']

    def deploy(self):
        copy(self, '*', src=self.package_folder, dst=self.deploy_folder)
