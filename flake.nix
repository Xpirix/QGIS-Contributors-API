{
  description = "QGIS Contributors API";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs { inherit system; };
        # Uncomment this to include PostgreSQL with PostGIS
        # postgresWithPostgis = pkgs.postgresql_17.withPackages (ps: [ ps.postgis ]);
      in {
        devShells = {
          # Django Backend Environment
          default = pkgs.mkShell {
            name = "backend-env";
            packages = with pkgs; [
              (python312.withPackages (ps: with ps; [
                (djangorestframework.override {
                  django = (django.override {
                    withGdal = true;
                  });
                })
                requests
              ]))
              # postgresWithPostgis
              git
              bashInteractive
            ];
            shellHook = ''
              echo "🐍 Django Backend Environment ready"
              echo "Run: python manage.py runserver"
            '';
          };
        };
      }
    );
}