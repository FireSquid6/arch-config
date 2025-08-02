
export interface Module {
// needs to be able to:
// - set up dotfiles
// - export packages for installation
// - set up services
}

// export function readPackageList()

export interface Provider {
  readonly tag: string;
  
  // check setup should be used to ensure that this provider
  // can actually be executed 
  checkSetup(): Promise<void>;

  installPackage(packageName: string): Promise<void>;
  installPackages(packageNames: string): Promise<void>;
  getInstalledPackages(): Promise<string[]>;
  removePackage(packageName: string): Promise<void>;
}

// TODO providers:
// - pacman
// - aur
// - nix env
// - apt
// - python
// - node
