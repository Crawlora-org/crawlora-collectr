require_relative "lib/crawlora/collectr/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-collectr"
  spec.version = Crawlora::Collectr::VERSION
  spec.summary = "Collectr API client for Crawlora (11 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Collectr API. Access trading card and sealed product discovery, set analytics, trending items, and public showcases. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-collectr", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-collectr/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
