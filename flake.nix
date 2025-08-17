{
  description = "Python development shell with Nix Flakes";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";  # or your preferred channel
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }: 
    flake-utils.lib.eachDefaultSystem (
      system:
      let
        pkgs = import nixpkgs { inherit system; };
      in
      {
        devShells.default = pkgs.mkShell {
          packages = with pkgs; [
            python313Packages.pygame
            SDL2
            SDL2_ttf
            SDL2_mixer
            SDL2_image
          ];
          shellHook = ''
            echo "PYTHON version: $(python --version)"
            echo "Ready to work with python!"
          '';
        };
      }
    );
}

