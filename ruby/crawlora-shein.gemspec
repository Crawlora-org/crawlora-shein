require_relative "lib/crawlora/shein/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-shein"
  spec.version = Crawlora::Shein::VERSION
  spec.summary = "SHEIN API client for Crawlora (17 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted SHEIN API. Access country catalogs, brands, product categories, search, deals, and storefronts. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-shein", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-shein/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
