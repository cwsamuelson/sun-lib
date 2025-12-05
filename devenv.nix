{ pkgs, lib, config, inputs, ... }:
{
  packages = with pkgs; [
    git

    cmake
    gcc
    gdb
    ninja
  ];

  languages = {
    python = {
      enable = true;
      venv = {
        enable = true;
        requirements = ''
          conan
          # mkdoxy
          spdx_license_list
        '';
      };
    };
  };

  scripts = {
    build.exec = ''
      conan build . $@
    '';

    clean.exec = ''
      rm -rf build $@
      # make clean $@
    '';
  };
}
